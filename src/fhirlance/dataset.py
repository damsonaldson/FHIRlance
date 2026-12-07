"""Strict JSON parsing and dataset-level file/directory validation runner."""

from __future__ import annotations

import json
import mmap
import os
import stat
import sys
from collections import deque
from concurrent.futures import Future, ProcessPoolExecutor
from contextlib import ExitStack, closing
from dataclasses import dataclass, field, replace
from itertools import repeat
from pathlib import Path
from typing import IO, TYPE_CHECKING, Any

from fhirlance.ig_loader import load_compiled_ig_bundle_with_version
from fhirlance.resource_validator import _build_bundle_index, validate_resource
from fhirlance.terminology import TxOptions, parse_tx_options
from fhirlance.versions import (
    DEFAULT_FHIR_VERSION,
    FhirVersion,
    get_compiled_profiles,
    get_version_bundle,
    normalize_fhir_version,
)

if TYPE_CHECKING:
    from collections.abc import Generator, Iterator, Sequence

    from fhirlance.profile_engine import CompiledProfile

_PERCENT_SCALE = 100.0
_FILE_READ_ERRORS = (OSError, UnicodeDecodeError, json.JSONDecodeError, ValueError)
_MMAP_FALLBACK_ERRORS = (OSError, ValueError)
_MMAP_SCAN_BLOCK_BYTES = 1024 * 1024  # 1 MiB O(1) newline scan window
DEFAULT_STREAM_CHUNK_BYTES = 1024 * 1024  # 1 MiB bounded chunk for O(1) parallel streaming
_MAX_DEFAULT_WORKERS = 8


@dataclass(frozen=True, slots=True)
class NdjsonByteChunk:
    """Line-aligned byte range ``[start_offset, end_offset)`` within an NDJSON file."""

    start_offset: int
    end_offset: int
    start_line: int


@dataclass(frozen=True, slots=True)
class StreamRecordResult:
    """Per-resource validation outcome emitted incrementally by streaming APIs."""

    file: str
    valid: bool
    line: int | None = None
    resource_type: str | None = None
    resource_id: str | None = None
    issues: tuple[str, ...] = ()
    warnings: tuple[str, ...] = ()
    error: str | None = None

    def to_dict(self) -> dict[str, Any]:
        """Serialize this streamed record into a JSON-compatible dictionary."""
        record: dict[str, Any] = {
            "file": self.file,
            "valid": self.valid,
        }
        if self.line is not None:
            record["line"] = self.line
        if self.resource_type is not None:
            record["resourceType"] = self.resource_type
        if self.resource_id is not None:
            record["id"] = self.resource_id
        if self.error is not None:
            record["error"] = self.error
        if self.issues:
            record["issues"] = list(self.issues)
        if self.warnings:
            record["warnings"] = list(self.warnings)
        return record


@dataclass(frozen=True, slots=True)
class _StreamConfig:
    parallel: bool = False
    workers: int = 4
    chunk_bytes: int = DEFAULT_STREAM_CHUNK_BYTES
    file_name: str = "<stdin>"


@dataclass(frozen=True, slots=True)
class _ValidationOptions:
    profile_urls: tuple[str, ...] | None = None
    ig_sources: tuple[str, ...] | None = None
    compiled_profiles: dict[str, CompiledProfile] | None = None
    tx_options: TxOptions = field(default_factory=TxOptions)
    bundle_index: dict[str, dict[str, Any]] | None = None
    skip_nested_entries: bool = False
    best_practice: bool = False
    enforce_must_support: bool = False
    unknown_profile: str = "ignore"
    fhir_version: FhirVersion = DEFAULT_FHIR_VERSION


def _reject_bad_json_constant(val: str) -> Any:
    raise ValueError(f"Invalid non-standard JSON numeric constant: {val}")


def loads_strict_json(raw: str) -> Any:
    """Parse JSON strictly, rejecting NaN, Infinity, and -Infinity."""
    return json.loads(raw, parse_constant=_reject_bad_json_constant)


def _record_validation(
    resource: Any,
    file_name: str,
    issues_list: list[dict[str, Any]],
    options: _ValidationOptions,
    *,
    line_no: int | None = None,
) -> bool:
    """Validate one resource and append any issues; return True if valid."""
    effective_ig = (
        options.compiled_profiles if options.compiled_profiles is not None else options.ig_sources
    )
    warnings: list[str] = []
    issues = validate_resource(
        resource,
        profile_urls=list(options.profile_urls) if options.profile_urls else None,
        ig_sources=effective_ig,
        fhir_version=options.fhir_version,
        tx=options.tx_options,
        _warnings_out=warnings,
        _bundle_index=options.bundle_index,
        _skip_nested_entries=options.skip_nested_entries,
        best_practice=options.best_practice,
        enforce_must_support=options.enforce_must_support,
        unknown_profile=options.unknown_profile,
    )
    res_id = resource.get("id") if isinstance(resource, dict) else None
    res_type = resource.get("resourceType") if isinstance(resource, dict) else None

    if warnings and not issues:
        warn_entry: dict[str, Any] = {
            "file": file_name,
            "resourceType": res_type,
            "id": res_id,
            "warnings": warnings,
        }
        if line_no is not None:
            warn_entry["line"] = line_no
        issues_list.append(warn_entry)
        return True

    if not issues:
        return True

    entry: dict[str, Any] = {
        "file": file_name,
        "resourceType": res_type,
        "id": res_id,
        "issues": issues,
    }
    if warnings:
        entry["warnings"] = warnings
    if line_no is not None:
        entry["line"] = line_no
    issues_list.append(entry)
    return False


def _iter_json_resources(data: Any) -> list[Any]:
    if isinstance(data, dict) and data.get("resourceType") == "Bundle":
        return [
            entry["resource"]
            for entry in (data.get("entry") or [])
            if isinstance(entry, dict) and entry.get("resource") is not None
        ]
    return [data]


def _validate_resource_batch(
    args: tuple[list[Any], str, _ValidationOptions],
) -> tuple[int, int, list[dict[str, Any]]]:
    """Picklable worker for validating a batch of in-memory resources from a Bundle."""
    batch, file_name, options = args
    issues_list: list[dict[str, Any]] = []
    valid = sum(int(_record_validation(res, file_name, issues_list, options)) for res in batch)
    return len(batch), valid, issues_list


def _bundle_applicable_profile_urls(
    options: _ValidationOptions,
) -> tuple[str, ...] | None:
    if not options.profile_urls:
        return None
    effective_map = (
        options.compiled_profiles
        if options.compiled_profiles is not None
        else get_compiled_profiles(options.fhir_version)
    )
    return tuple(
        url
        for url in options.profile_urls
        if (prof := effective_map.get(url) or effective_map.get(url.split("|", 1)[0])) is not None
        and prof.base_type == "Bundle"
    )


def _prepare_bundle_validation(
    data: Any,
    file_name: str,
    issues_list: list[dict[str, Any]],
    options: _ValidationOptions,
) -> tuple[int, _ValidationOptions]:
    if not isinstance(data, dict) or data.get("resourceType") != "Bundle":
        return 0, options
    bundle_index = _build_bundle_index(
        data, resource_models=get_version_bundle(options.fhir_version).resource_models
    )
    bundle_opts = replace(options, bundle_index=bundle_index)
    bundle_profile_urls = _bundle_applicable_profile_urls(options)
    bundle_valid = _record_validation(
        data,
        file_name,
        issues_list,
        replace(bundle_opts, skip_nested_entries=True, profile_urls=bundle_profile_urls),
    )
    return (0 if bundle_valid else 1), bundle_opts


def _validate_json_file(
    path: Path,
    options: _ValidationOptions,
) -> tuple[int, int, list[dict[str, Any]]]:
    issues_list: list[dict[str, Any]] = []
    try:
        data = loads_strict_json(path.read_text(encoding="utf-8"))
    except _FILE_READ_ERRORS as exc:
        issues_list.append({"file": path.name, "error": str(exc)})
        return 0, 0, issues_list

    extra_total, bundle_opts = _prepare_bundle_validation(data, path.name, issues_list, options)
    resources = _iter_json_resources(data)
    valid = sum(
        int(_record_validation(res, path.name, issues_list, bundle_opts)) for res in resources
    )
    return len(resources) + extra_total, valid, issues_list


def _default_worker_count(workers: int | None = None) -> int:
    if workers is not None:
        return max(1, workers)
    return min(_MAX_DEFAULT_WORKERS, os.cpu_count() or 4)


def _count_newlines_in_range(mm: mmap.mmap, start: int, end: int) -> int:
    count = 0
    pos = start
    while pos < end:
        next_pos = min(pos + _MMAP_SCAN_BLOCK_BYTES, end)
        count += mm[pos:next_pos].count(b"\n")
        pos = next_pos
    return count


def iter_ndjson_byte_chunks(
    path: Path,
    *,
    num_chunks: int | None = None,
    chunk_bytes: int | None = None,
) -> Generator[NdjsonByteChunk, None, None]:
    """Yield line-aligned ``NdjsonByteChunk`` slices over a regular NDJSON file using ``mmap``.

    Uses O(1) memory while scanning for newline boundaries. Because UTF-8 is self-synchronizing
    and ``0x0A`` never appears inside multi-byte sequences, byte-level newline scanning never
    splits a multi-byte UTF-8 character.
    """
    st = path.stat()
    if not stat.S_ISREG(st.st_mode):
        raise OSError(f"Path is not a regular seekable file: {path}")
    if st.st_size == 0:
        return

    with path.open("rb") as handle:
        fd_stat = os.fstat(handle.fileno())
        if not stat.S_ISREG(fd_stat.st_mode):
            raise OSError(f"Path is not a regular seekable file: {path}")
        if fd_stat.st_size == 0:
            return
        with mmap.mmap(handle.fileno(), 0, access=mmap.ACCESS_READ) as mm:
            file_size = len(mm)
            if chunk_bytes is not None:
                step = max(1, chunk_bytes)
            else:
                target_chunks = _default_worker_count(num_chunks)
                step = max(1, (file_size + target_chunks - 1) // target_chunks)

            start = 0
            line_no = 1
            while start < file_size:
                target_end = min(start + step, file_size)
                if target_end < file_size:
                    nl = mm.find(b"\n", target_end)
                    end = file_size if nl == -1 else nl + 1
                else:
                    end = file_size
                yield NdjsonByteChunk(start, end, line_no)
                if end < file_size:
                    line_no += _count_newlines_in_range(mm, start, end)
                start = end


def compute_ndjson_byte_chunks(
    path: Path,
    *,
    num_chunks: int | None = None,
    chunk_bytes: int | None = None,
) -> list[NdjsonByteChunk]:
    """Compute all line-aligned byte chunks for a regular NDJSON file via ``mmap``."""
    return list(iter_ndjson_byte_chunks(path, num_chunks=num_chunks, chunk_bytes=chunk_bytes))


def _iter_mmap_chunk_lines(
    mm: mmap.mmap,
    chunk: NdjsonByteChunk,
) -> Iterator[tuple[int, bytes]]:
    pos = chunk.start_offset
    end = min(chunk.end_offset, len(mm))
    line_no = chunk.start_line
    while pos < end:
        nl = mm.find(b"\n", pos, end)
        line_end = end if nl == -1 else nl
        raw_line = mm[pos:line_end]
        pos = end if nl == -1 else nl + 1
        yield line_no, raw_line
        line_no += 1


def _validate_single_resource_result(
    resource: Any,
    file_name: str,
    options: _ValidationOptions,
    *,
    line_no: int | None = None,
) -> StreamRecordResult:
    effective_ig = (
        options.compiled_profiles if options.compiled_profiles is not None else options.ig_sources
    )
    warnings: list[str] = []
    issues = validate_resource(
        resource,
        profile_urls=list(options.profile_urls) if options.profile_urls else None,
        ig_sources=effective_ig,
        fhir_version=options.fhir_version,
        tx=options.tx_options,
        _warnings_out=warnings,
        _bundle_index=options.bundle_index,
        _skip_nested_entries=options.skip_nested_entries,
        best_practice=options.best_practice,
        enforce_must_support=options.enforce_must_support,
        unknown_profile=options.unknown_profile,
    )
    res_id = resource.get("id") if isinstance(resource, dict) else None
    res_type = resource.get("resourceType") if isinstance(resource, dict) else None
    return StreamRecordResult(
        file=file_name,
        valid=not issues,
        line=line_no,
        resource_type=str(res_type) if res_type is not None else None,
        resource_id=str(res_id) if res_id is not None else None,
        issues=tuple(issues),
        warnings=tuple(warnings),
    )


def _validate_raw_ndjson_line_for_stream(
    raw_line: bytes,
    line_no: int,
    file_name: str,
    options: _ValidationOptions,
) -> StreamRecordResult | None:
    stripped = raw_line.strip()
    if not stripped:
        return None
    try:
        line_str = stripped.decode("utf-8")
        resource = loads_strict_json(line_str)
    except (UnicodeDecodeError, json.JSONDecodeError, ValueError) as exc:
        return StreamRecordResult(
            file=file_name,
            valid=False,
            line=line_no,
            error=str(exc),
        )
    return _validate_single_resource_result(
        resource,
        file_name,
        options,
        line_no=line_no,
    )


def _validate_mmap_chunk_lines(
    mm: mmap.mmap,
    chunk: NdjsonByteChunk,
    file_name: str,
    options: _ValidationOptions,
) -> tuple[int, int, list[dict[str, Any]]]:
    total = 0
    valid = 0
    issues_list: list[dict[str, Any]] = []
    for line_no, raw_line in _iter_mmap_chunk_lines(mm, chunk):
        stripped = raw_line.strip()
        if not stripped:
            continue
        try:
            line_str = stripped.decode("utf-8")
        except UnicodeDecodeError as exc:
            issues_list.append({"file": file_name, "line": line_no, "error": str(exc)})
            continue
        total += 1
        try:
            resource = loads_strict_json(line_str)
        except (json.JSONDecodeError, ValueError) as exc:
            issues_list.append({"file": file_name, "line": line_no, "error": str(exc)})
            continue
        valid += int(
            _record_validation(
                resource,
                file_name,
                issues_list,
                options,
                line_no=line_no,
            )
        )
    return total, valid, issues_list


def _validate_ndjson_byte_chunk(
    args: tuple[str, NdjsonByteChunk, _ValidationOptions],
) -> tuple[int, int, list[dict[str, Any]]]:
    """Picklable worker validating a line-aligned byte chunk via zero-copy ``mmap``."""
    path_str, chunk, options = args
    path = Path(path_str)
    with ExitStack() as stack:
        try:
            handle = stack.enter_context(path.open("rb"))
            mm = stack.enter_context(mmap.mmap(handle.fileno(), 0, access=mmap.ACCESS_READ))
        except _MMAP_FALLBACK_ERRORS as exc:
            return 0, 0, [{"file": path.name, "error": str(exc)}]
        return _validate_mmap_chunk_lines(mm, chunk, path.name, options)


def _stream_ndjson_byte_chunk_worker(
    args: tuple[str, NdjsonByteChunk, _ValidationOptions],
) -> list[StreamRecordResult]:
    """Picklable worker returning ``StreamRecordResult`` items for one byte-offset chunk."""
    path_str, chunk, options = args
    path = Path(path_str)
    with ExitStack() as stack:
        try:
            handle = stack.enter_context(path.open("rb"))
            mm = stack.enter_context(mmap.mmap(handle.fileno(), 0, access=mmap.ACCESS_READ))
        except _MMAP_FALLBACK_ERRORS as exc:
            return [StreamRecordResult(file=path.name, valid=False, error=str(exc))]
        results: list[StreamRecordResult] = []
        for line_no, raw_line in _iter_mmap_chunk_lines(mm, chunk):
            rec = _validate_raw_ndjson_line_for_stream(raw_line, line_no, path.name, options)
            if rec is not None:
                results.append(rec)
        return results


def _validate_ndjson_text_fallback(
    path: Path,
    options: _ValidationOptions,
) -> tuple[int, int, list[dict[str, Any]]]:
    total = 0
    valid = 0
    issues_list: list[dict[str, Any]] = []
    try:
        with path.open("r", encoding="utf-8") as handle:
            for line_no, line in enumerate(handle, 1):
                line_str = line.strip()
                if not line_str:
                    continue
                total += 1
                try:
                    resource = loads_strict_json(line_str)
                except (json.JSONDecodeError, ValueError) as exc:
                    issues_list.append({"file": path.name, "line": line_no, "error": str(exc)})
                    continue
                valid += int(
                    _record_validation(
                        resource,
                        path.name,
                        issues_list,
                        options,
                        line_no=line_no,
                    )
                )
    except (OSError, UnicodeDecodeError) as exc:
        issues_list.append({"file": path.name, "error": str(exc)})
    return total, valid, issues_list


def _validate_ndjson_file(
    path: Path,
    options: _ValidationOptions,
) -> tuple[int, int, list[dict[str, Any]]]:
    try:
        st = path.stat()
    except OSError as exc:
        return 0, 0, [{"file": path.name, "error": str(exc)}]
    if not stat.S_ISREG(st.st_mode):
        return _validate_ndjson_text_fallback(path, options)
    if st.st_size == 0:
        return 0, 0, []
    with ExitStack() as stack:
        try:
            handle = stack.enter_context(path.open("rb"))
            mm = stack.enter_context(mmap.mmap(handle.fileno(), 0, access=mmap.ACCESS_READ))
        except _MMAP_FALLBACK_ERRORS:
            stack.close()
            return _validate_ndjson_text_fallback(path, options)
        return _validate_mmap_chunk_lines(mm, NdjsonByteChunk(0, len(mm), 1), path.name, options)


def _validate_file(
    path_str: str,
    options: _ValidationOptions,
) -> tuple[int, int, list[dict[str, Any]]]:
    """Worker function to validate a single JSON or NDJSON file."""
    path = Path(path_str)
    suffix = path.suffix.lower()
    if suffix == ".json":
        return _validate_json_file(path, options)
    if suffix == ".ndjson":
        return _validate_ndjson_file(path, options)
    return 0, 0, []


def _validate_json_file_parallel(
    path: Path,
    options: _ValidationOptions,
) -> tuple[int, int, list[dict[str, Any]]]:
    issues_list: list[dict[str, Any]] = []
    try:
        data = loads_strict_json(path.read_text(encoding="utf-8"))
    except _FILE_READ_ERRORS as exc:
        issues_list.append({"file": path.name, "error": str(exc)})
        return 0, 0, issues_list

    extra_total, bundle_opts = _prepare_bundle_validation(data, path.name, issues_list, options)
    resources = _iter_json_resources(data)
    if len(resources) <= 1:
        valid = sum(
            int(_record_validation(res, path.name, issues_list, bundle_opts)) for res in resources
        )
        return len(resources) + extra_total, valid, issues_list

    workers = _default_worker_count()
    chunk_size = max(1, (len(resources) + workers - 1) // workers)
    chunks = [
        (resources[i : i + chunk_size], path.name, bundle_opts)
        for i in range(0, len(resources), chunk_size)
    ]
    total_count = extra_total
    valid_count = 0
    all_issues: list[dict[str, Any]] = list(issues_list)
    with ProcessPoolExecutor(max_workers=workers) as pool:
        for t, v, issues in pool.map(_validate_resource_batch, chunks):
            total_count += t
            valid_count += v
            all_issues.extend(issues)
    return total_count, valid_count, all_issues


def _validate_ndjson_file_parallel(
    path: Path,
    options: _ValidationOptions,
) -> tuple[int, int, list[dict[str, Any]]]:
    try:
        st = path.stat()
    except OSError as exc:
        return 0, 0, [{"file": path.name, "error": str(exc)}]
    if not stat.S_ISREG(st.st_mode):
        return _validate_ndjson_text_fallback(path, options)
    if st.st_size == 0:
        return 0, 0, []

    workers = _default_worker_count()
    try:
        chunks = compute_ndjson_byte_chunks(path, num_chunks=workers)
    except _MMAP_FALLBACK_ERRORS:
        return _validate_ndjson_text_fallback(path, options)

    if len(chunks) <= 1:
        return (
            _validate_ndjson_byte_chunk((str(path), chunks[0], options)) if chunks else (0, 0, [])
        )

    chunk_args = [(str(path), chunk, options) for chunk in chunks]
    total_count = 0
    valid_count = 0
    all_issues: list[dict[str, Any]] = []
    with ProcessPoolExecutor(max_workers=min(workers, len(chunks))) as pool:
        for t, v, issues in pool.map(_validate_ndjson_byte_chunk, chunk_args):
            total_count += t
            valid_count += v
            all_issues.extend(issues)
    return total_count, valid_count, all_issues


def _validate_file_parallel(
    path_str: str,
    options: _ValidationOptions,
) -> tuple[int, int, list[dict[str, Any]]]:
    """Validate a single file using intra-file chunked parallelism if it has multiple items."""
    path = Path(path_str)
    suffix = path.suffix.lower()
    if suffix == ".json":
        return _validate_json_file_parallel(path, options)
    if suffix == ".ndjson":
        return _validate_ndjson_file_parallel(path, options)
    return 0, 0, []


def _collect_dataset_files(target_path: Path) -> list[str]:
    if target_path.is_file() or not target_path.is_dir():
        return [str(target_path)]
    discovered = sorted(list(target_path.glob("**/*.json")) + list(target_path.glob("**/*.ndjson")))
    return [str(p) for p in discovered]


def _build_validation_options(
    profile_urls: list[str] | None,
    ig_sources: Sequence[str | Path] | None,
    kwargs: dict[str, Any],
) -> _ValidationOptions:
    raw_ver = kwargs.get("fhir_version")
    if ig_sources:
        ver, compiled_map, _ = load_compiled_ig_bundle_with_version(
            ig_sources, fhir_version=raw_ver
        )
    else:
        ver = normalize_fhir_version(raw_ver)
        compiled_map = None
    tx_raw = kwargs.get("tx", "local")
    strict_extensible = bool(kwargs.get("strict_extensible", False))
    tx_options = (
        tx_raw
        if isinstance(tx_raw, TxOptions)
        else parse_tx_options(tx_raw, strict_extensible=strict_extensible, fhir_version=ver)
    )
    return _ValidationOptions(
        profile_urls=tuple(profile_urls) if profile_urls else None,
        ig_sources=tuple(str(s) for s in ig_sources) if ig_sources else None,
        compiled_profiles=compiled_map,
        tx_options=tx_options,
        best_practice=bool(kwargs.get("best_practice", False)),
        enforce_must_support=bool(kwargs.get("enforce_must_support", False)),
        unknown_profile=str(kwargs.get("unknown_profile", "ignore")),
        fhir_version=ver,
    )


def _stream_ndjson_io(
    stream: IO[str] | IO[bytes],
    file_name: str,
    options: _ValidationOptions,
) -> Generator[StreamRecordResult, None, None]:
    try:
        for line_no, raw_line in enumerate(stream, 1):
            if isinstance(raw_line, (bytes, bytearray)):
                rec = _validate_raw_ndjson_line_for_stream(
                    bytes(raw_line), line_no, file_name, options
                )
                if rec is not None:
                    yield rec
                continue
            line_str = str(raw_line).strip()
            if not line_str:
                continue
            try:
                resource = loads_strict_json(line_str)
            except (json.JSONDecodeError, ValueError) as exc:
                yield StreamRecordResult(
                    file=file_name,
                    valid=False,
                    line=line_no,
                    error=str(exc),
                )
                continue
            yield _validate_single_resource_result(
                resource,
                file_name,
                options,
                line_no=line_no,
            )
    except (OSError, UnicodeDecodeError) as exc:
        yield StreamRecordResult(file=file_name, valid=False, error=str(exc))


def _stream_ndjson_text_fallback(
    path: Path,
    options: _ValidationOptions,
) -> Iterator[StreamRecordResult]:
    try:
        with path.open("r", encoding="utf-8") as handle:
            yield from _stream_ndjson_io(handle, path.name, options)
    except OSError as exc:
        yield StreamRecordResult(file=path.name, valid=False, error=str(exc))


def _stream_ndjson_mmap_serial(
    path: Path,
    options: _ValidationOptions,
) -> Iterator[StreamRecordResult]:
    with ExitStack() as stack:
        try:
            handle = stack.enter_context(path.open("rb"))
            mm = stack.enter_context(mmap.mmap(handle.fileno(), 0, access=mmap.ACCESS_READ))
        except _MMAP_FALLBACK_ERRORS:
            stack.close()
            yield from _stream_ndjson_text_fallback(path, options)
            return
        chunk = NdjsonByteChunk(0, len(mm), 1)
        for line_no, raw_line in _iter_mmap_chunk_lines(mm, chunk):
            rec = _validate_raw_ndjson_line_for_stream(raw_line, line_no, path.name, options)
            if rec is not None:
                yield rec


def _stream_ndjson_mmap_parallel(
    path: Path,
    options: _ValidationOptions,
    config: _StreamConfig,
) -> Iterator[StreamRecordResult]:
    max_workers = max(1, config.workers)
    max_in_flight = max_workers * 2

    with closing(iter_ndjson_byte_chunks(path, chunk_bytes=config.chunk_bytes)) as chunk_iter:
        try:
            first_chunk = next(chunk_iter, None)
        except _MMAP_FALLBACK_ERRORS:
            yield from _stream_ndjson_text_fallback(path, options)
            return

        if first_chunk is None:
            return

        second_chunk = next(chunk_iter, None)
        if second_chunk is None:
            yield from _stream_ndjson_mmap_serial(path, options)
            return

        pending: deque[Future[list[StreamRecordResult]]] = deque()
        with ProcessPoolExecutor(max_workers=max_workers) as pool:
            pending.append(
                pool.submit(_stream_ndjson_byte_chunk_worker, (str(path), first_chunk, options))
            )
            pending.append(
                pool.submit(_stream_ndjson_byte_chunk_worker, (str(path), second_chunk, options))
            )
            for chunk in chunk_iter:
                while len(pending) >= max_in_flight:
                    yield from pending.popleft().result()
                pending.append(
                    pool.submit(_stream_ndjson_byte_chunk_worker, (str(path), chunk, options))
                )
            while pending:
                yield from pending.popleft().result()


def _stream_ndjson_path(
    path: Path,
    options: _ValidationOptions,
    config: _StreamConfig,
) -> Iterator[StreamRecordResult]:
    try:
        st = path.stat()
    except OSError as exc:
        yield StreamRecordResult(file=path.name, valid=False, error=str(exc))
        return
    if not stat.S_ISREG(st.st_mode):
        yield from _stream_ndjson_text_fallback(path, options)
        return
    if st.st_size == 0:
        return
    if config.parallel:
        yield from _stream_ndjson_mmap_parallel(path, options, config)
        return
    yield from _stream_ndjson_mmap_serial(path, options)


def _stream_json_path(
    path: Path,
    options: _ValidationOptions,
) -> Iterator[StreamRecordResult]:
    try:
        data = loads_strict_json(path.read_text(encoding="utf-8"))
    except _FILE_READ_ERRORS as exc:
        yield StreamRecordResult(file=path.name, valid=False, error=str(exc))
        return

    bundle_opts = options
    if isinstance(data, dict) and data.get("resourceType") == "Bundle":
        bundle_index = _build_bundle_index(
            data, resource_models=get_version_bundle(options.fhir_version).resource_models
        )
        bundle_opts = replace(options, bundle_index=bundle_index)
        bundle_profile_urls = _bundle_applicable_profile_urls(options)
        bundle_res = _validate_single_resource_result(
            data,
            path.name,
            replace(bundle_opts, skip_nested_entries=True, profile_urls=bundle_profile_urls),
        )
        if not bundle_res.valid or bundle_res.warnings:
            yield bundle_res

    for res in _iter_json_resources(data):
        yield _validate_single_resource_result(res, path.name, bundle_opts)


def _stream_target_files(
    files: list[str],
    options: _ValidationOptions,
    config: _StreamConfig,
) -> Generator[StreamRecordResult, None, None]:
    for file_str in files:
        file_path = Path(file_str)
        suffix = file_path.suffix.lower()
        if suffix == ".json":
            yield from _stream_json_path(file_path, options)
        elif suffix == ".ndjson" or not file_path.is_file():
            yield from _stream_ndjson_path(file_path, options, config)


def stream_validate_dataset(
    target: Path | str | IO[str] | IO[bytes],
    parallel: bool = False,
    profile_urls: list[str] | None = None,
    ig_sources: Sequence[str | Path] | None = None,
    **kwargs: Any,
) -> Generator[StreamRecordResult, None, None]:
    """Stream per-resource validation results in O(1) memory.

    Accepts a `.ndjson`/`.json` file path, directory, ``"-"`` (stdin), or an open
    text/binary stream. Regular `.ndjson` files use zero-copy ``mmap`` byte-offset
    chunking; empty files, pipes/stdin, and non-seekable streams fall back cleanly.
    """
    options = _build_validation_options(profile_urls, ig_sources, kwargs)
    config = _StreamConfig(
        parallel=parallel,
        workers=_default_worker_count(kwargs.get("workers")),
        chunk_bytes=max(1, int(kwargs.get("chunk_bytes", DEFAULT_STREAM_CHUNK_BYTES))),
        file_name=str(kwargs.get("file_name", "<stdin>")),
    )

    if hasattr(target, "readline"):
        return _stream_ndjson_io(target, config.file_name, options)  # type: ignore[arg-type]
    if str(target) == "-":
        return _stream_ndjson_io(sys.stdin, config.file_name, options)

    target_path = Path(str(target))
    if not target_path.exists():
        raise FileNotFoundError(f"Path not found: {target_path}")

    files = _collect_dataset_files(target_path)
    return _stream_target_files(files, options, config)


def validate_dataset(
    target: Path | str,
    parallel: bool = False,
    profile_urls: list[str] | None = None,
    ig_sources: Sequence[str | Path] | None = None,
    **kwargs: Any,
) -> dict[str, Any]:
    """Validate a single file or all FHIR bundles / NDJSON files in a directory."""
    target_path = Path(target)
    if not target_path.exists():
        raise FileNotFoundError(f"Path not found: {target_path}")

    files = _collect_dataset_files(target_path)
    options = _build_validation_options(profile_urls, ig_sources, kwargs)
    total_resources = 0
    valid_resources = 0
    all_issues: list[dict[str, Any]] = []

    if parallel and len(files) > 1:
        with ProcessPoolExecutor() as pool:
            for total_count, valid_count, issues in pool.map(
                _validate_file, files, repeat(options)
            ):
                total_resources += total_count
                valid_resources += valid_count
                all_issues.extend(issues)
    elif parallel and len(files) == 1:
        total_resources, valid_resources, all_issues = _validate_file_parallel(files[0], options)
    else:
        for file_path in files:
            total_count, valid_count, issues = _validate_file(file_path, options)
            total_resources += total_count
            valid_resources += valid_count
            all_issues.extend(issues)

    compliance_rate = (
        (valid_resources / total_resources * _PERCENT_SCALE) if total_resources > 0 else 0.0
    )
    issues_only = [item for item in all_issues if "error" in item or item.get("issues")]
    warnings_only = [item for item in all_issues if item.get("warnings")]
    return {
        "directory": str(target_path),
        "total_resources": total_resources,
        "valid_resources": valid_resources,
        "invalid_resources": total_resources - valid_resources,
        "compliance_rate": compliance_rate,
        "issues": issues_only,
        "warnings": warnings_only,
    }
