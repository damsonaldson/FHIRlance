package io.fhirlance.hapi;

import ca.uhn.fhir.context.FhirContext;
import ca.uhn.fhir.interceptor.api.Hook;
import ca.uhn.fhir.interceptor.api.Interceptor;
import ca.uhn.fhir.interceptor.api.Pointcut;
import ca.uhn.fhir.rest.api.RestOperationTypeEnum;
import ca.uhn.fhir.rest.api.server.RequestDetails;
import ca.uhn.fhir.rest.server.exceptions.BaseServerResponseException;
import ca.uhn.fhir.rest.server.exceptions.InvalidRequestException;
import ca.uhn.fhir.rest.server.exceptions.UnprocessableEntityException;
import org.hl7.fhir.instance.model.api.IBaseOperationOutcome;
import org.hl7.fhir.r4.model.OperationOutcome;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;

import java.io.ByteArrayOutputStream;
import java.io.IOException;
import java.net.StandardProtocolFamily;
import java.net.UnixDomainSocketAddress;
import java.nio.ByteBuffer;
import java.nio.channels.SelectionKey;
import java.nio.channels.Selector;
import java.nio.channels.SocketChannel;
import java.nio.charset.StandardCharsets;
import java.nio.file.Path;
import java.util.EnumSet;
import java.util.List;
import java.util.Locale;
import java.util.Map;
import java.util.Set;
import java.util.concurrent.TimeUnit;

/**
 * Standalone HAPI FHIR / Smile CDR raw-byte validation interceptor for {@code fhirlance serve}.
 *
 * <p>Hooks {@link Pointcut#SERVER_INCOMING_REQUEST_POST_PROCESSED} to inspect raw JSON request
 * bytes over a Unix Domain Socket (Java 16+ {@link UnixDomainSocketAddress}) before HAPI parses
 * the payload into JVM AST models.
 *
 * <p>Environment variables:
 * <ul>
 *   <li>{@code FHIRLANCE_UDS_PATH} — Unix Domain Socket path (default: {@code /run/fhirlance.sock})</li>
 *   <li>{@code FHIRLANCE_FAIL_CLOSED} — Fail-closed policy; defaults to {@code true} (returns HTTP
 *       503 + {@code OperationOutcome} if {@code fhirlance serve} is unreachable or times out). Set
 *       to {@code false} to fail-open with a warning log.</li>
 *   <li>{@code FHIRLANCE_TIMEOUT_MS} — Total socket deadline in milliseconds (default: {@code 5000})</li>
 * </ul>
 */
@Interceptor
public class FhirLanceRawByteInterceptor {

    private static final Logger LOG = LoggerFactory.getLogger(FhirLanceRawByteInterceptor.class);

    public static final String ENV_UDS_PATH = "FHIRLANCE_UDS_PATH";
    public static final String ENV_FAIL_CLOSED = "FHIRLANCE_FAIL_CLOSED";
    public static final String ENV_TIMEOUT_MS = "FHIRLANCE_TIMEOUT_MS";

    public static final String DEFAULT_UDS_PATH = "/run/fhirlance.sock";
    public static final long DEFAULT_TIMEOUT_MS = 5_000L;
    private static final long MIN_TIMEOUT_MS = 100L;
    private static final int MAX_RESPONSE_BYTES = 16 * 1024 * 1024;
    private static final int READ_BUFFER_SIZE = 8192;

    private static final Set<RestOperationTypeEnum> VALIDATED_OPERATIONS = EnumSet.of(
            RestOperationTypeEnum.CREATE,
            RestOperationTypeEnum.UPDATE,
            RestOperationTypeEnum.TRANSACTION,
            RestOperationTypeEnum.BATCH
    );

    private final Path socketPath;
    private final boolean failClosed;
    private final long timeoutMs;

    /** Constructs an interceptor configured from environment variables. */
    public FhirLanceRawByteInterceptor() {
        this(
                Path.of(envOrDefault(ENV_UDS_PATH, DEFAULT_UDS_PATH)),
                parseFailClosed(System.getenv(ENV_FAIL_CLOSED)),
                parseTimeoutMs(System.getenv(ENV_TIMEOUT_MS))
        );
    }

    /** Constructs an interceptor with explicit socket path, fail-closed policy, and timeout. */
    public FhirLanceRawByteInterceptor(Path socketPath, boolean failClosed, long timeoutMs) {
        if (socketPath == null) {
            throw new IllegalArgumentException("socketPath must not be null");
        }
        this.socketPath = socketPath;
        this.failClosed = failClosed;
        this.timeoutMs = Math.max(MIN_TIMEOUT_MS, timeoutMs);
    }

    @Hook(Pointcut.SERVER_INCOMING_REQUEST_POST_PROCESSED)
    public void validateRawBytes(RequestDetails requestDetails) {
        if (requestDetails == null || !VALIDATED_OPERATIONS.contains(requestDetails.getRestOperationType())) {
            return;
        }
        if (isNonJsonContentType(requestDetails.getHeader("Content-Type"))) {
            return;
        }

        byte[] rawBody = requestDetails.loadRequestContents();
        if (rawBody == null || rawBody.length == 0) {
            return;
        }

        String profileHeader = collectProfileHeader(requestDetails);
        HttpResponse response;
        try {
            response = postFilterOverUds(rawBody, profileHeader);
        } catch (IOException ex) {
            handleValidatorUnavailable(
                    requestDetails,
                    "FHIRlance validation sidecar unavailable at " + socketPath + ": " + ex.getMessage(),
                    ex
            );
            return;
        }

        handleFilterResponse(requestDetails, response);
    }

    private void handleFilterResponse(RequestDetails requestDetails, HttpResponse response) {
        if (response.statusCode == 204 || (response.statusCode >= 200 && response.statusCode < 300)) {
            return;
        }
        if (response.statusCode == 422) {
            IBaseOperationOutcome outcome = parseOutcome(requestDetails.getFhirContext(), response.body,
                    OperationOutcome.IssueType.INVALID, "FHIRlance validation failed");
            throw new UnprocessableEntityException("FHIRlance validation failed", outcome);
        }
        if (response.statusCode == 400) {
            IBaseOperationOutcome outcome = parseOutcome(requestDetails.getFhirContext(), response.body,
                    OperationOutcome.IssueType.INVALID, "Invalid FHIR JSON request payload");
            throw new InvalidRequestException("Invalid FHIR JSON request payload", outcome);
        }
        if (response.statusCode == 413) {
            IBaseOperationOutcome outcome = parseOutcome(requestDetails.getFhirContext(), response.body,
                    OperationOutcome.IssueType.TOOLONG, "FHIR payload exceeds FHIRlance max body limit");
            throw new FhirLanceStatusException(413, "Payload Too Large", outcome);
        }

        handleValidatorUnavailable(
                requestDetails,
                "FHIRlance validation sidecar returned unexpected HTTP " + response.statusCode,
                null
        );
    }

    private void handleValidatorUnavailable(RequestDetails requestDetails, String message, Throwable cause) {
        if (!failClosed) {
            LOG.warn("FHIRlance fail-open (FHIRLANCE_FAIL_CLOSED=false): {}", message, cause);
            return;
        }
        LOG.error("FHIRlance fail-closed (HTTP 503): {}", message, cause);
        OperationOutcome outcome = buildOutcome(
                OperationOutcome.IssueSeverity.FATAL,
                OperationOutcome.IssueType.TRANSIENT,
                message
        );
        throw new FhirLanceStatusException(503, message, outcome);
    }

    private HttpResponse postFilterOverUds(byte[] body, String profileHeader) throws IOException {
        byte[] headerBytes = buildHttpRequestHeaders(body.length, profileHeader);
        UnixDomainSocketAddress address = UnixDomainSocketAddress.of(socketPath);
        long deadlineNanos = System.nanoTime() + TimeUnit.MILLISECONDS.toNanos(timeoutMs);

        try (SocketChannel channel = SocketChannel.open(StandardProtocolFamily.UNIX);
             Selector selector = Selector.open()) {
            channel.configureBlocking(false);
            if (!channel.connect(address)) {
                waitForOp(channel, selector, SelectionKey.OP_CONNECT, deadlineNanos);
                if (!channel.finishConnect()) {
                    throw new IOException("Failed to complete Unix Domain Socket connection");
                }
            }

            writeAll(channel, selector, ByteBuffer.wrap(headerBytes), deadlineNanos);
            writeAll(channel, selector, ByteBuffer.wrap(body), deadlineNanos);
            byte[] rawResponse = readAll(channel, selector, deadlineNanos);
            return parseHttpResponse(rawResponse);
        }
    }

    private static byte[] buildHttpRequestHeaders(int contentLength, String profileHeader) {
        StringBuilder sb = new StringBuilder(256);
        // HTTP/1.0 avoids chunked transfer encoding while preserving Content-Length & Connection: close.
        sb.append("POST /filter HTTP/1.0\r\n");
        sb.append("Host: localhost\r\n");
        sb.append("Content-Type: application/fhir+json; charset=utf-8\r\n");
        sb.append("Content-Length: ").append(contentLength).append("\r\n");
        if (profileHeader != null && !profileHeader.isEmpty()) {
            sb.append("X-FHIR-Profile: ").append(profileHeader).append("\r\n");
        }
        sb.append("Connection: close\r\n\r\n");
        return sb.toString().getBytes(StandardCharsets.ISO_8859_1);
    }

    private static void writeAll(
            SocketChannel channel,
            Selector selector,
            ByteBuffer buffer,
            long deadlineNanos
    ) throws IOException {
        while (buffer.hasRemaining()) {
            if (System.nanoTime() >= deadlineNanos) {
                throw new IOException("Timed out writing request to FHIRlance sidecar");
            }
            int written = channel.write(buffer);
            if (written == 0) {
                waitForOp(channel, selector, SelectionKey.OP_WRITE, deadlineNanos);
            }
        }
    }

    private static byte[] readAll(
            SocketChannel channel,
            Selector selector,
            long deadlineNanos
    ) throws IOException {
        ByteArrayOutputStream out = new ByteArrayOutputStream(1024);
        ByteBuffer buf = ByteBuffer.allocate(READ_BUFFER_SIZE);
        while (true) {
            if (System.nanoTime() >= deadlineNanos) {
                throw new IOException("Timed out reading response from FHIRlance sidecar");
            }
            buf.clear();
            int read = channel.read(buf);
            if (read == -1) {
                return out.toByteArray();
            }
            if (read == 0) {
                waitForOp(channel, selector, SelectionKey.OP_READ, deadlineNanos);
                continue;
            }
            if (out.size() + read > MAX_RESPONSE_BYTES) {
                throw new IOException("FHIRlance response exceeded " + MAX_RESPONSE_BYTES + " bytes");
            }
            out.write(buf.array(), 0, read);
        }
    }

    private static void waitForOp(
            SocketChannel channel,
            Selector selector,
            int interestOp,
            long deadlineNanos
    ) throws IOException {
        long remainingMs = TimeUnit.NANOSECONDS.toMillis(deadlineNanos - System.nanoTime());
        if (remainingMs <= 0) {
            throw new IOException("Timed out waiting for FHIRlance sidecar");
        }
        SelectionKey key = channel.register(selector, interestOp);
        try {
            int ready = selector.select(remainingMs);
            selector.selectedKeys().clear();
            if (ready == 0) {
                throw new IOException("Timed out waiting for FHIRlance sidecar");
            }
        } finally {
            key.cancel();
            selector.selectNow();
        }
    }

    private static HttpResponse parseHttpResponse(byte[] raw) throws IOException {
        int sep = indexOfHeaderEnd(raw);
        if (sep < 0) {
            throw new IOException("Malformed HTTP response from FHIRlance sidecar");
        }
        String head = new String(raw, 0, sep, StandardCharsets.ISO_8859_1);
        int lineEnd = head.indexOf("\r\n");
        String statusLine = lineEnd >= 0 ? head.substring(0, lineEnd) : head;
        String[] parts = statusLine.split(" ");
        if (parts.length < 2) {
            throw new IOException("Invalid HTTP status line: " + statusLine);
        }
        int statusCode;
        try {
            statusCode = Integer.parseInt(parts[1].trim());
        } catch (NumberFormatException ex) {
            throw new IOException("Non-numeric HTTP status code: " + statusLine, ex);
        }
        int bodyOffset = sep + 4;
        String body = bodyOffset < raw.length
                ? new String(raw, bodyOffset, raw.length - bodyOffset, StandardCharsets.UTF_8)
                : "";
        return new HttpResponse(statusCode, body);
    }

    private static int indexOfHeaderEnd(byte[] raw) {
        for (int i = 0; i <= raw.length - 4; i++) {
            if (raw[i] == '\r' && raw[i + 1] == '\n' && raw[i + 2] == '\r' && raw[i + 3] == '\n') {
                return i;
            }
        }
        return -1;
    }

    private static IBaseOperationOutcome parseOutcome(
            FhirContext ctx,
            String body,
            OperationOutcome.IssueType fallbackType,
            String fallbackDiagnostics
    ) {
        if (ctx != null && body != null && !body.isBlank()) {
            try {
                return ctx.newJsonParser().parseResource(OperationOutcome.class, body);
            } catch (RuntimeException ex) {
                LOG.debug("Failed to parse OperationOutcome from FHIRlance response", ex);
            }
        }
        return buildOutcome(OperationOutcome.IssueSeverity.ERROR, fallbackType, fallbackDiagnostics);
    }

    private static OperationOutcome buildOutcome(
            OperationOutcome.IssueSeverity severity,
            OperationOutcome.IssueType type,
            String diagnostics
    ) {
        OperationOutcome outcome = new OperationOutcome();
        outcome.addIssue()
                .setSeverity(severity)
                .setCode(type)
                .setDiagnostics(diagnostics);
        return outcome;
    }

    private static String collectProfileHeader(RequestDetails requestDetails) {
        StringBuilder sb = new StringBuilder();
        List<String> headers = requestDetails.getHeaders("X-FHIR-Profile");
        if (headers != null) {
            for (String header : headers) {
                appendSanitized(sb, header);
            }
        }
        Map<String, String[]> params = requestDetails.getParameters();
        String[] queryProfiles = params != null ? params.get("profile") : null;
        if (queryProfiles != null) {
            for (String profile : queryProfiles) {
                appendSanitized(sb, profile);
            }
        }
        return sb.toString();
    }

    private static void appendSanitized(StringBuilder sb, String value) {
        if (value == null) {
            return;
        }
        String clean = value.replace("\r", "").replace("\n", "").trim();
        if (clean.isEmpty()) {
            return;
        }
        if (sb.length() > 0) {
            sb.append(',');
        }
        sb.append(clean);
    }

    private static boolean isNonJsonContentType(String contentType) {
        if (contentType == null || contentType.isBlank()) {
            return false;
        }
        String lower = contentType.toLowerCase(Locale.ROOT);
        return !lower.contains("json");
    }

    private static String envOrDefault(String key, String fallback) {
        String val = System.getenv(key);
        return (val == null || val.isBlank()) ? fallback : val.trim();
    }

    private static boolean parseFailClosed(String raw) {
        return raw == null || !"false".equalsIgnoreCase(raw.trim());
    }

    private static long parseTimeoutMs(String raw) {
        if (raw == null || raw.isBlank()) {
            return DEFAULT_TIMEOUT_MS;
        }
        try {
            return Math.max(MIN_TIMEOUT_MS, Long.parseLong(raw.trim()));
        } catch (NumberFormatException ex) {
            LOG.warn("Invalid {}='{}'; using default {}ms", ENV_TIMEOUT_MS, raw, DEFAULT_TIMEOUT_MS);
            return DEFAULT_TIMEOUT_MS;
        }
    }

    private record HttpResponse(int statusCode, String body) {
    }

    private static final class FhirLanceStatusException extends BaseServerResponseException {
        private static final long serialVersionUID = 1L;

        private FhirLanceStatusException(int statusCode, String message, IBaseOperationOutcome outcome) {
            super(statusCode, message, outcome);
        }
    }
}
