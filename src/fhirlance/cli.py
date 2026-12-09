"""CLI entrypoint for FHIRlance."""

from __future__ import annotations

import argparse
import sys
import time
from contextlib import nullcontext
from pathlib import Path
from typing import Any

from fhirlance.dataset import stream_validate_dataset, validate_dataset
from fhirlance.formatters import (
    STREAM_OUTPUT_FORMATS,
    SUPPORTED_OUTPUT_FORMATS,
    format_dataset_report,
    format_stream_record,
)
from fhirlance.observability import LOG_FORMATS, resolve_default_log_format
from fhirlance.pkg_manager import install_package
from fhirlance.server import (
    DEFAULT_HOST,
    DEFAULT_MAX_BODY_BYTES,
    DEFAULT_PORT,
    DEFAULT_WORKERS,
    ServeBindOptions,
    ServerConfig,
    run_server,
)
from fhirlance.versions import SUPPORTED_FHIR_VERSIONS

_MAX_DISPLAYED_ISSUES = 20
_CLI_USAGE_EXIT_CODE = 2


def _add_validation_args(parser: argparse.ArgumentParser) -> None:
    parser.add_argument(
        "--fhir-version",
        choices=SUPPORTED_FHIR_VERSIONS,
        default=None,
        dest="fhir_version",
        help=(
            "Target FHIR version: r4, r4b, or r5 "
            "(default: auto-detected from -ig package.json, else r4)"
        ),
    )
    parser.add_argument(
        "-ig",
        "--ig",
        action="append",
        default=None,
        dest="ig_sources",
        help=(
            "FHIR IG package (.tgz, directory, StructureDefinition JSON, "
            "or package#version) to load at runtime (repeatable)"
        ),
    )
    parser.add_argument(
        "-tx",
        "--tx",
        "-term",
        "--term",
        dest="tx",
        default="local",
        help="Terminology validation mode: local (default), off, or remote TX server URL",
    )
    parser.add_argument(
        "--strict-extensible",
        action="store_true",
        help="Treat extensible binding violations with unknown code systems as errors",
    )
    parser.add_argument(
        "--best-practice",
        action="store_true",
        help=(
            "Emit best-practice warnings "
            "(dom-6 narrative, Observation.performer, preferred bindings)"
        ),
    )
    parser.add_argument(
        "--enforce-must-support",
        action="store_true",
        help="Require all profile mustSupport elements to be present",
    )
    parser.add_argument(
        "--unknown-profile",
        choices=("ignore", "warning", "error"),
        default="ignore",
        help="Behavior when a resource declares an unknown profile URL (default: ignore)",
    )


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="fhirlance",
        description="High-performance FHIR R4 structural and IG profile validator.",
    )
    parser.add_argument("target", type=Path, help="FHIR JSON/NDJSON file or directory to validate")
    parser.add_argument(
        "--profile",
        action="append",
        default=None,
        help="Additional StructureDefinition profile URL to validate against (repeatable)",
    )
    parser.add_argument(
        "--parallel",
        action="store_true",
        help="Validate multiple files across worker processes",
    )
    parser.add_argument(
        "--stream",
        action="store_true",
        help=(
            "Stream validation results incrementally in O(1) memory "
            "(supports text, json, and operation-outcome; use '-' for stdin)"
        ),
    )
    _add_validation_args(parser)
    parser.add_argument(
        "--format",
        choices=SUPPORTED_OUTPUT_FORMATS,
        default=None,
        dest="output_format",
        help="Output format: text (default), json, operation-outcome, sarif, junit",
    )
    parser.add_argument(
        "--operation-outcome",
        action="store_true",
        dest="as_operation_outcome",
        help=(
            "Emit standard FHIR R4 OperationOutcome JSON (shorthand for --format operation-outcome)"
        ),
    )
    parser.add_argument(
        "--json",
        action="store_true",
        dest="as_json",
        help="Print full JSON report (shorthand for --format json)",
    )
    parser.add_argument(
        "-o",
        "--output",
        type=Path,
        default=None,
        dest="output_path",
        help="Write output to file instead of stdout",
    )
    return parser


def _format_text_lines(report: dict[str, Any], elapsed: float) -> list[str]:
    lines = [
        f"Validated {report['total_resources']} resource(s) in {elapsed:.4f}s | "
        f"valid={report['valid_resources']} invalid={report['invalid_resources']} "
        f"({report['compliance_rate']:.2f}%)"
    ]
    lines.extend(f"  - {item}" for item in report.get("issues", [])[:_MAX_DISPLAYED_ISSUES])
    return lines


def _build_pkg_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="fhirlance pkg",
        description="Manage FHIRlance Implementation Guide packages.",
    )
    subparsers = parser.add_subparsers(dest="pkg_command", required=True)
    install_parser = subparsers.add_parser(
        "install",
        help="Download and install a FHIR IG package (<id>#<version> or <id>)",
    )
    install_parser.add_argument("package", help="Package spec (<id>#<version> or <id>)")
    install_parser.add_argument(
        "--cache-dir",
        type=Path,
        default=None,
        help="Override FHIRlance package cache directory",
    )
    install_parser.add_argument(
        "--no-deps",
        action="store_true",
        help="Skip recursive installation of package dependencies",
    )
    return parser


def _run_pkg_command(pkg_argv: list[str]) -> int:
    args = _build_pkg_parser().parse_args(pkg_argv)
    if args.pkg_command == "install":
        try:
            installed = install_package(
                args.package,
                cache_dir=args.cache_dir,
                include_deps=not args.no_deps,
            )
        except (ValueError, RuntimeError, OSError) as exc:
            print(f"Error: {exc}", file=sys.stderr)
            return 1
        for path in installed:
            print(f"Installed: {path}")
        return 0
    return _CLI_USAGE_EXIT_CODE


def _build_serve_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="fhirlance serve",
        description="Run the persistent FHIRlance ASGI validation daemon (UDS / HTTP).",
    )
    parser.add_argument(
        "--uds",
        default=None,
        help="Unix Domain Socket path to bind (e.g. /run/fhirlance.sock)",
    )
    parser.add_argument(
        "--host",
        default=DEFAULT_HOST,
        help=f"TCP host address to bind when --uds is not set (default: {DEFAULT_HOST})",
    )
    parser.add_argument(
        "--port",
        type=int,
        default=DEFAULT_PORT,
        help=f"TCP port to bind when --uds is not set (default: {DEFAULT_PORT})",
    )
    parser.add_argument(
        "--workers",
        type=int,
        default=DEFAULT_WORKERS,
        help=f"Number of uvicorn worker processes (default: {DEFAULT_WORKERS})",
    )
    parser.add_argument(
        "--max-body-bytes",
        type=int,
        default=DEFAULT_MAX_BODY_BYTES,
        help=(
            f"Maximum allowed HTTP request body size in bytes (default: {DEFAULT_MAX_BODY_BYTES})"
        ),
    )
    parser.add_argument(
        "--log-format",
        choices=sorted(LOG_FORMATS),
        default=resolve_default_log_format(),
        help="Structured PHI-free audit log format: json or text (env: FHIRLANCE_LOG_FORMAT)",
    )
    parser.add_argument(
        "--otel-endpoint",
        default=None,
        help=(
            "OpenTelemetry OTLP/HTTP trace exporter endpoint URL "
            "(also reads OTEL_EXPORTER_OTLP_ENDPOINT; requires fhirlance[otel])"
        ),
    )
    parser.add_argument(
        "--include-provenance-extension",
        action="store_true",
        help="Attach a FHIRlance provenance extension to OperationOutcome responses",
    )
    _add_validation_args(parser)
    return parser


def _run_serve_command(serve_argv: list[str]) -> int:
    args = _build_serve_parser().parse_args(serve_argv)
    config = ServerConfig(
        ig_sources=tuple(args.ig_sources or ()),
        tx=args.tx,
        strict_extensible=args.strict_extensible,
        best_practice=args.best_practice,
        enforce_must_support=args.enforce_must_support,
        unknown_profile=args.unknown_profile,
        max_body_bytes=args.max_body_bytes,
        fhir_version=args.fhir_version,
        log_format=args.log_format,
        otel_endpoint=args.otel_endpoint,
        include_provenance_extension=args.include_provenance_extension,
    )
    bind = ServeBindOptions(
        host=args.host,
        port=args.port,
        uds=args.uds,
        workers=args.workers,
    )
    try:
        run_server(config, bind)
    except (FileNotFoundError, ValueError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return _CLI_USAGE_EXIT_CODE
    except (RuntimeError, OSError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1
    return 0


def _resolve_output_format(args: argparse.Namespace) -> str:
    if args.output_format:
        return str(args.output_format)
    if args.as_operation_outcome:
        return "operation-outcome"
    if args.as_json:
        return "json"
    return "text"


def _run_stream_command(args: argparse.Namespace, effective_format: str) -> int:
    if effective_format not in STREAM_OUTPUT_FORMATS:
        print(
            f"Error: --stream is not compatible with --format {effective_format!r} "
            f"(supported streaming formats: {', '.join(STREAM_OUTPUT_FORMATS)})",
            file=sys.stderr,
        )
        return _CLI_USAGE_EXIT_CODE

    t0 = time.perf_counter()
    try:
        records = stream_validate_dataset(
            args.target,
            parallel=args.parallel,
            profile_urls=args.profile,
            ig_sources=args.ig_sources,
            tx=args.tx,
            strict_extensible=args.strict_extensible,
            best_practice=args.best_practice,
            enforce_must_support=args.enforce_must_support,
            unknown_profile=args.unknown_profile,
            fhir_version=args.fhir_version,
        )
    except (FileNotFoundError, ValueError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return _CLI_USAGE_EXIT_CODE

    total = 0
    valid = 0
    has_error = False
    with (
        args.output_path.open("w", encoding="utf-8")
        if args.output_path
        else nullcontext(sys.stdout)
    ) as out_handle:
        for record in records:
            out_handle.write(f"{format_stream_record(record, effective_format)}\n")
            if args.output_path is None:
                out_handle.flush()
            if record.error is not None and record.line is None:
                has_error = True
                continue
            total += 1
            if record.valid:
                valid += 1
            else:
                has_error = True

        if effective_format == "text":
            elapsed = time.perf_counter() - t0
            invalid = total - valid
            compliance = (valid / total * 100.0) if total > 0 else 0.0
            out_handle.write(
                f"Validated {total} resource(s) in {elapsed:.4f}s | "
                f"valid={valid} invalid={invalid} ({compliance:.2f}%)\n"
            )
            if args.output_path is None:
                out_handle.flush()

    return 0 if (not has_error and valid == total) else 1


def main(argv: list[str] | None = None) -> int:
    """Run the FHIRlance CLI and return a POSIX exit status."""
    effective_argv = sys.argv[1:] if argv is None else argv
    if effective_argv and effective_argv[0] == "pkg":
        return _run_pkg_command(effective_argv[1:])
    if effective_argv and effective_argv[0] == "serve":
        return _run_serve_command(effective_argv[1:])

    args = _build_parser().parse_args(effective_argv)
    effective_format = _resolve_output_format(args)
    if args.stream:
        return _run_stream_command(args, effective_format)

    t0 = time.perf_counter()
    try:
        report = validate_dataset(
            args.target,
            parallel=args.parallel,
            profile_urls=args.profile,
            ig_sources=args.ig_sources,
            tx=args.tx,
            strict_extensible=args.strict_extensible,
            best_practice=args.best_practice,
            enforce_must_support=args.enforce_must_support,
            unknown_profile=args.unknown_profile,
            fhir_version=args.fhir_version,
        )
    except (FileNotFoundError, ValueError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return _CLI_USAGE_EXIT_CODE

    elapsed = time.perf_counter() - t0
    report["elapsed_seconds"] = round(elapsed, 4)

    formatted = format_dataset_report(
        report,
        effective_format,
        max_displayed_issues=_MAX_DISPLAYED_ISSUES,
    )

    if args.output_path:
        args.output_path.write_text(formatted, encoding="utf-8")
    else:
        print(formatted)

    return 0 if (report["invalid_resources"] == 0 and not report["issues"]) else 1


if __name__ == "__main__":
    sys.exit(main())
