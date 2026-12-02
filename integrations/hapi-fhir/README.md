# HAPI FHIR / Smile CDR Raw-Byte Interceptor

[`FhirLanceRawByteInterceptor.java`](FhirLanceRawByteInterceptor.java) is a standalone, single-file Java 16+ interceptor for **HAPI FHIR** and **Smile CDR** that validates incoming JSON writes (`CREATE`, `UPDATE`, `TRANSACTION`, `BATCH`) against a co-located `fhirlance serve` sidecar over a Unix Domain Socket (`/run/fhirlance.sock`) **before** HAPI parses the payload into JVM AST models.

## Features
- **Zero extra dependencies**: Uses standard Java 16+ `java.net.UnixDomainSocketAddress` and `java.nio.channels.SocketChannel` with a non-blocking `Selector` deadline timeout.
- **Raw-byte interception**: Hooks `Pointcut.SERVER_INCOMING_REQUEST_POST_PROCESSED` and calls `requestDetails.loadRequestContents()`, rejecting invalid payloads with `HTTP 422 Unprocessable Entity` + FHIR R4 `OperationOutcome` before Jackson/HAPI model allocation or database transactions.
- **Fail-closed by default**: Returns `HTTP 503 Service Unavailable` with a `fatal` / `transient` `OperationOutcome` if `fhirlance serve` is unreachable or times out. Set `FHIRLANCE_FAIL_CLOSED=false` to fail-open with a warning log.
- **Profile propagation**: Forwards incoming `X-FHIR-Profile` headers and `?profile=` query parameters to `fhirlance serve`.

## Configuration (Environment Variables)

| Variable | Default | Description |
| :--- | :--- | :--- |
| `FHIRLANCE_UDS_PATH` | `/run/fhirlance.sock` | Unix Domain Socket path bound by `fhirlance serve --uds`. |
| `FHIRLANCE_FAIL_CLOSED` | `true` | Reject writes with HTTP `503` + `OperationOutcome` when the sidecar is unavailable. Set to `false` to fail-open. |
| `FHIRLANCE_TIMEOUT_MS` | `5000` | End-to-end UDS connect/write/read deadline in milliseconds (minimum `100`). |

## Registration

### HAPI FHIR JPA Server Starter (Spring Boot)
Copy [`FhirLanceRawByteInterceptor.java`](FhirLanceRawByteInterceptor.java) into your project's source tree and register it with `RestfulServer`:

```java
import ca.uhn.fhir.rest.server.RestfulServer;
import io.fhirlance.hapi.FhirLanceRawByteInterceptor;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;

@Configuration
public class FhirLanceInterceptorConfig {
    @Bean
    public FhirLanceRawByteInterceptor fhirLanceRawByteInterceptor(RestfulServer restfulServer) {
        FhirLanceRawByteInterceptor interceptor = new FhirLanceRawByteInterceptor();
        restfulServer.registerInterceptor(interceptor);
        return interceptor;
    }
}
```

### Smile CDR
Compile the class into a JAR placed in Smile CDR's `customerlib/` directory and add `io.fhirlance.hapi.FhirLanceRawByteInterceptor` to your FHIR Endpoint module's **Interceptor Bean Types** configuration.

## Running the Sidecar

```bash
fhirlance serve --uds /run/fhirlance.sock --workers 4
```

See [`deploy/kubernetes/pod-hapi-sidecar.yaml`](../../deploy/kubernetes/pod-hapi-sidecar.yaml) for a complete co-located Kubernetes Pod manifest.
