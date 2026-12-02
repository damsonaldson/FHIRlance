"""Tests for zero-copy mmap byte-offset chunking and O(1)-memory --stream NDJSON validation."""

from __future__ import annotations

import io
import json
import os
import sys
import threading
from pathlib import Path
from typing import Any
from unittest.mock import patch

import pytest

from fhirlance import (
    STREAM_OUTPUT_FORMATS,
    NdjsonByteChunk,
    StreamRecordResult,
    compute_ndjson_byte_chunks,
    format_stream_record,
    iter_ndjson_byte_chunks,
    stream_validate_dataset,
    validate_dataset,
    validate_resource,
)
from fhirlance.cli import main as cli_main
from fhirlance.dataset import (
    _stream_ndjson_byte_chunk_worker,
    _stream_ndjson_path,
    _StreamConfig,
    _validate_ndjson_byte_chunk,
    _validate_ndjson_file,
    _validate_ndjson_file_parallel,
    _ValidationOptions,
)


def _valid_patient(pid: str = "pat-1", family: str = "Smith") -> dict[str, Any]:
    return {
        "resourceType": "Patient",
        "id": pid,
        "name": [{"family": family, "given": ["Alice"]}],
        "gender": "female",
        "birthDate": "1990-01-01",
    }


def _invalid_patient(pid: str = "bad-1") -> dict[str, Any]:
    return {
        "resourceType": "Patient",
        "id": pid,
        "gender": "not-a-valid-gender",
    }


def _valid_bundle(bid: str = "bnd-1") -> dict[str, Any]:
    return {
        "resourceType": "Bundle",
        "id": bid,
        "type": "collection",
        "entry": [
            {
                "fullUrl": "urn:uuid:11111111-1111-1111-1111-111111111111",
                "resource": _valid_patient("bp-1"),
            },
            {
                "fullUrl": "urn:uuid:22222222-2222-2222-2222-222222222222",
                "resource": {
                    "resourceType": "Observation",
                    "id": "bo-1",
                    "status": "final",
                    "code": {"text": "Heart rate"},
                    "subject": {"reference": "urn:uuid:11111111-1111-1111-1111-111111111111"},
                },
            },
        ],
    }


def _invalid_bundle(bid: str = "bnd-bad") -> dict[str, Any]:
    return {
        "resourceType": "Bundle",
        "id": bid,
        "type": "collection",
        "entry": [
            {
                "resource": _invalid_patient("bp-bad"),
            }
        ],
    }


class _NonSeekableTextStream:
    """Minimal non-seekable text stream wrapper simulating a pipe."""

    def __init__(self, lines: list[str]) -> None:
        self._iter = iter(lines)

    def __iter__(self) -> _NonSeekableTextStream:
        return self

    def __next__(self) -> str:
        return next(self._iter)

    def readline(self) -> str:
        try:
            return next(self._iter)
        except StopIteration:
            return ""

    def fileno(self) -> int:
        raise io.UnsupportedOperation("fileno")

    def seek(self, _offset: int, _whence: int = 0) -> int:
        raise io.UnsupportedOperation("seek")


# ==============================================================================
# 1. Zero-Copy mmap Byte-Offset Chunking
# ==============================================================================


class TestMmapByteOffsetChunking:
    def test_empty_file_produces_no_chunks(self, tmp_path: Path) -> None:
        empty = tmp_path / "empty.ndjson"
        empty.write_bytes(b"")
        assert compute_ndjson_byte_chunks(empty) == []
        assert list(iter_ndjson_byte_chunks(empty, chunk_bytes=64)) == []

    def test_single_line_with_and_without_trailing_newline(self, tmp_path: Path) -> None:
        line = json.dumps(_valid_patient("p1")).encode("utf-8")

        with_nl = tmp_path / "with_nl.ndjson"
        with_nl.write_bytes(line + b"\n")
        chunks_nl = compute_ndjson_byte_chunks(with_nl, num_chunks=4)
        assert chunks_nl == [NdjsonByteChunk(0, len(line) + 1, 1)]

        no_nl = tmp_path / "no_nl.ndjson"
        no_nl.write_bytes(line)
        chunks_no_nl = compute_ndjson_byte_chunks(no_nl, num_chunks=4)
        assert chunks_no_nl == [NdjsonByteChunk(0, len(line), 1)]

    def test_contiguous_line_aligned_chunks_and_exact_line_numbers(self, tmp_path: Path) -> None:
        raw = (
            json.dumps(_valid_patient("p1"))
            + "\n\n"
            + json.dumps(_valid_patient("p2"))
            + "\r\n"
            + json.dumps(_valid_patient("p3"))
            + "\n"
            + json.dumps(_valid_patient("p4"))
        ).encode("utf-8")
        nd = tmp_path / "mixed_newlines.ndjson"
        nd.write_bytes(raw)

        chunks = compute_ndjson_byte_chunks(nd, chunk_bytes=40)
        assert len(chunks) >= 3
        assert chunks[0].start_offset == 0
        assert chunks[0].start_line == 1
        assert chunks[-1].end_offset == len(raw)

        for idx in range(len(chunks) - 1):
            assert chunks[idx].end_offset == chunks[idx + 1].start_offset
            # Every non-final chunk must end immediately after '\n'
            assert raw[chunks[idx].end_offset - 1 : chunks[idx].end_offset] == b"\n"

        # Verify line numbers yielded match enumerate(..., 1)
        streamed = list(stream_validate_dataset(nd, parallel=True, chunk_bytes=40, workers=2))
        assert [(r.resource_id, r.line) for r in streamed] == [
            ("p1", 1),
            ("p2", 3),
            ("p3", 4),
            ("p4", 5),
        ]

    def test_multibyte_utf8_boundaries_never_split_codepoints(self, tmp_path: Path) -> None:
        # 2-byte (é/ü), 3-byte (中文/€), and 4-byte (🏥/🩺) UTF-8 sequences
        families = [
            "Müller-Élodie",
            "张伟-临床€",
            "Hospital🏥Clinic🩺",
            "Ñoño-日本語-🧬",
            "Æther-Ωmega",
        ]
        lines = [json.dumps(_valid_patient(f"u-{i}", family=fam)) for i, fam in enumerate(families)]
        content = "\n".join(lines).encode("utf-8")
        nd = tmp_path / "utf8.ndjson"
        nd.write_bytes(content)

        # Sweep chunk_bytes across tiny sizes so target_end lands mid-codepoint repeatedly
        for chunk_bytes in (1, 3, 7, 13, 29, 64):
            chunks = compute_ndjson_byte_chunks(nd, chunk_bytes=chunk_bytes)
            assert chunks[0].start_offset == 0
            assert chunks[-1].end_offset == len(content)
            for chunk in chunks:
                # Decoding each chunk slice as strict UTF-8 must succeed
                decoded = content[chunk.start_offset : chunk.end_offset].decode("utf-8")
                assert decoded

        rep_seq = validate_dataset(nd, parallel=False)
        rep_par = validate_dataset(nd, parallel=True)
        assert rep_seq["total_resources"] == 5
        assert rep_seq["valid_resources"] == 5
        assert rep_par == rep_seq

    def test_mmap_fallback_when_mmap_raises_oserror(self, tmp_path: Path) -> None:
        nd = tmp_path / "fallback.ndjson"
        nd.write_text(
            json.dumps(_valid_patient("p1")) + "\n" + json.dumps(_invalid_patient("p2")) + "\n",
            encoding="utf-8",
        )
        opts = _ValidationOptions()

        with patch("fhirlance.dataset.mmap.mmap", side_effect=OSError("mmap disabled")):
            tot_s, val_s, issues_s = _validate_ndjson_file(nd, opts)
            assert tot_s == 2
            assert val_s == 1
            assert len(issues_s) == 1
            assert issues_s[0]["line"] == 2

            tot, val, issues = _validate_ndjson_file_parallel(nd, opts)
            assert tot == 2
            assert val == 1
            assert len(issues) == 1
            assert issues[0]["line"] == 2

            streamed_serial = list(stream_validate_dataset(nd, parallel=False))
            assert [(r.resource_id, r.valid, r.line) for r in streamed_serial] == [
                ("p1", True, 1),
                ("p2", False, 2),
            ]

            streamed_parallel = list(stream_validate_dataset(nd, parallel=True, chunk_bytes=32))
            assert [(r.resource_id, r.valid, r.line) for r in streamed_parallel] == [
                ("p1", True, 1),
                ("p2", False, 2),
            ]

    def test_worker_handles_mmap_oserror_gracefully(self, tmp_path: Path) -> None:
        missing = tmp_path / "vanished.ndjson"
        chunk = NdjsonByteChunk(0, 10, 1)
        opts = _ValidationOptions()

        tot, val, issues = _validate_ndjson_byte_chunk((str(missing), chunk, opts))
        assert (tot, val) == (0, 0)
        assert len(issues) == 1
        assert "error" in issues[0]

        recs = _stream_ndjson_byte_chunk_worker((str(missing), chunk, opts))
        assert len(recs) == 1
        assert recs[0].valid is False
        assert recs[0].error is not None

    @pytest.mark.skipif(sys.platform == "win32", reason="POSIX FIFO test")
    def test_fifo_pipe_fallback_serial_parallel_and_stream(self, tmp_path: Path) -> None:
        fifo = tmp_path / "pipe.ndjson"
        os.mkfifo(fifo)
        payload = (
            json.dumps(_valid_patient("fifo-1"))
            + "\n"
            + json.dumps(_invalid_patient("fifo-2"))
            + "\n"
        ).encode("utf-8")

        def _writer() -> None:
            with fifo.open("wb") as fh:
                fh.write(payload)

        # 1. iter_ndjson_byte_chunks rejects non-regular file cleanly
        with pytest.raises(OSError, match="not a regular seekable file"):
            list(iter_ndjson_byte_chunks(fifo))

        # 2. _validate_ndjson_file falls back cleanly
        t1 = threading.Thread(target=_writer)
        t1.start()
        tot, val, issues = _validate_ndjson_file(fifo, _ValidationOptions())
        t1.join(timeout=5)
        assert (tot, val) == (2, 1)
        assert issues[0]["line"] == 2

        # 3. _validate_ndjson_file_parallel falls back cleanly
        t2 = threading.Thread(target=_writer)
        t2.start()
        tot_p, val_p, issues_p = _validate_ndjson_file_parallel(fifo, _ValidationOptions())
        t2.join(timeout=5)
        assert (tot_p, val_p) == (2, 1)
        assert issues_p[0]["line"] == 2

        # 4. stream_validate_dataset falls back cleanly
        t3 = threading.Thread(target=_writer)
        t3.start()
        recs = list(stream_validate_dataset(fifo, parallel=True))
        t3.join(timeout=5)
        assert [(r.resource_id, r.valid, r.line) for r in recs] == [
            ("fifo-1", True, 1),
            ("fifo-2", False, 2),
        ]


# ==============================================================================
# 2. Multi-Worker Parity, Bundles in NDJSON, Malformed Lines & Streams
# ==============================================================================


class TestStreamingAndParity:
    def test_multi_worker_parity_with_standard_mode_and_bundles(self, tmp_path: Path) -> None:
        nd = tmp_path / "complex.ndjson"
        lines: list[str] = []
        for i in range(6):
            lines.append(json.dumps(_valid_patient(f"vp-{i}")))
            lines.append("")  # blank line
            lines.append(json.dumps(_invalid_patient(f"ip-{i}")))
        lines.append(json.dumps(_valid_bundle("bnd-ok")))
        lines.append(json.dumps(_invalid_bundle("bnd-fail")))
        lines.append("{malformed json line")
        lines.append('{"resourceType": "Patient", "id": "nan-pat", "multipleBirthInteger": NaN}')
        nd.write_text("\n".join(lines), encoding="utf-8")  # intentionally no trailing newline

        rep_seq = validate_dataset(nd, parallel=False)
        rep_par = validate_dataset(nd, parallel=True)

        assert rep_par == rep_seq
        assert rep_seq["total_resources"] == 16
        assert rep_seq["valid_resources"] == 7  # 6 valid patients + 1 valid bundle
        assert rep_seq["invalid_resources"] == 9  # 6 invalid patients + 1 invalid bundle + 2 parse

        stream_seq = list(stream_validate_dataset(nd, parallel=False))
        stream_par = list(stream_validate_dataset(nd, parallel=True, chunk_bytes=128, workers=3))

        assert stream_par == stream_seq
        assert len(stream_seq) == rep_seq["total_resources"]
        assert sum(1 for r in stream_seq if r.valid) == rep_seq["valid_resources"]
        assert sum(1 for r in stream_seq if not r.valid) == rep_seq["invalid_resources"]

        # Verify exact issue line numbers match validate_dataset
        stream_fail_lines = [r.line for r in stream_seq if not r.valid]
        dataset_fail_lines = [item["line"] for item in rep_seq["issues"]]
        assert stream_fail_lines == dataset_fail_lines

        # Verify Bundle entries were validated inside NDJSON
        bnd_fail_rec = next(r for r in stream_seq if r.resource_id == "bnd-fail")
        assert bnd_fail_rec.resource_type == "Bundle"
        assert bnd_fail_rec.valid is False
        assert any("entry[0].resource" in iss for iss in bnd_fail_rec.issues)

    def test_in_memory_and_non_seekable_streams(self) -> None:
        text_lines = [
            json.dumps(_valid_patient("s1")) + "\n",
            "   \n",
            "{bad json\n",
            json.dumps(_invalid_patient("s2")) + "\n",
        ]
        # Non-seekable text stream
        recs = list(
            stream_validate_dataset(
                _NonSeekableTextStream(text_lines),  # type: ignore[arg-type]
                file_name="pipe.ndjson",
            )
        )
        assert [(r.file, r.line, r.valid, r.resource_id, r.error is not None) for r in recs] == [
            ("pipe.ndjson", 1, True, "s1", False),
            ("pipe.ndjson", 3, False, None, True),
            ("pipe.ndjson", 4, False, "s2", False),
        ]

        # Binary stream (including invalid UTF-8 line)
        raw_stream = io.BytesIO(
            json.dumps(_valid_patient("b1")).encode("utf-8") + b"\n\n\xff\xfe\n"
        )
        bin_recs = list(stream_validate_dataset(raw_stream, file_name="bin.ndjson"))
        assert len(bin_recs) == 2
        assert bin_recs[0].valid is True
        assert bin_recs[0].resource_id == "b1"
        assert bin_recs[1].valid is False
        assert bin_recs[1].line == 3
        assert bin_recs[1].error is not None

    def test_stream_empty_and_missing_and_json_and_directory(self, tmp_path: Path) -> None:
        empty = tmp_path / "empty.ndjson"
        empty.write_text("", encoding="utf-8")
        assert list(stream_validate_dataset(empty)) == []
        assert list(stream_validate_dataset(empty, parallel=True)) == []

        with pytest.raises(FileNotFoundError, match="Path not found"):
            stream_validate_dataset(tmp_path / "does_not_exist.ndjson")

        # Direct _stream_ndjson_path on missing file yields error record
        missing_recs = list(
            _stream_ndjson_path(
                tmp_path / "missing.ndjson",
                _ValidationOptions(),
                _StreamConfig(),
            )
        )
        assert len(missing_recs) == 1
        assert missing_recs[0].error is not None

        # JSON single resource, JSON Bundle (valid & invalid), corrupt JSON, and directory
        (tmp_path / "one.json").write_text(json.dumps(_valid_patient("j1")), encoding="utf-8")
        (tmp_path / "bnd.json").write_text(json.dumps(_valid_bundle("jb1")), encoding="utf-8")
        (tmp_path / "bad.json").write_text("{corrupt", encoding="utf-8")
        (tmp_path / "notes.txt").write_text("ignored", encoding="utf-8")

        dir_recs = list(stream_validate_dataset(tmp_path))
        files_seen = {r.file for r in dir_recs}
        assert files_seen == {"one.json", "bnd.json", "bad.json"}
        assert any(r.file == "bad.json" and r.error is not None for r in dir_recs)

        # Invalid outer Bundle in .json file emits outer Bundle record + entries
        bad_outer = tmp_path / "bad_outer.json"
        bad_outer.write_text(
            json.dumps(
                {
                    "resourceType": "Bundle",
                    "id": "outer-bad",
                    "type": "invalid-bundle-type",
                    "entry": [{"resource": _valid_patient("inside-1")}],
                }
            ),
            encoding="utf-8",
        )
        outer_recs = list(stream_validate_dataset(bad_outer))
        assert outer_recs[0].resource_type == "Bundle"
        assert outer_recs[0].valid is False
        assert outer_recs[1].resource_id == "inside-1"
        assert outer_recs[1].valid is True

    def test_stream_single_chunk_parallel_avoids_pool_and_preserves_results(
        self, tmp_path: Path
    ) -> None:
        nd = tmp_path / "small.ndjson"
        nd.write_text(json.dumps(_valid_patient("only-1")) + "\n", encoding="utf-8")
        recs = list(stream_validate_dataset(nd, parallel=True, chunk_bytes=1024 * 1024))
        assert len(recs) == 1
        assert recs[0].resource_id == "only-1"
        assert recs[0].valid is True

    def test_stream_early_close_releases_mmap_and_post_yield_error_does_not_duplicate(
        self, tmp_path: Path
    ) -> None:
        nd = tmp_path / "early_close.ndjson"
        nd.write_text(
            "\n".join(json.dumps(_valid_patient(f"ec-{i}")) for i in range(10)) + "\n",
            encoding="utf-8",
        )
        gen = stream_validate_dataset(nd, parallel=True, chunk_bytes=64, workers=2)
        first = next(gen)
        assert first.resource_id == "ec-0"
        gen.close()
        # Unlinking immediately confirms mmap/FD handles are closed (critical on Windows)
        nd.unlink()
        assert not nd.exists()

        # Post-yield ValueError in serial mmap must propagate rather than re-emitting from byte 0
        nd2 = tmp_path / "post_yield.ndjson"
        nd2.write_text(
            json.dumps(_valid_patient("py-1")) + "\n" + json.dumps(_valid_patient("py-2")) + "\n",
            encoding="utf-8",
        )
        seen: list[str | None] = []
        stream = stream_validate_dataset(nd2, parallel=False)
        with patch(
            "fhirlance.dataset.validate_resource",
            side_effect=[[], ValueError("unexpected validator bug")],
        ):
            seen.append(next(stream).resource_id)
            with pytest.raises(ValueError, match="unexpected validator bug"):
                next(stream)
        assert seen == ["py-1"]


# ==============================================================================
# 3. Stream Formatters & CLI --stream Integration
# ==============================================================================


class TestStreamFormattersAndCLI:
    def test_format_stream_record_all_variants(self) -> None:
        ok_rec = StreamRecordResult(
            file="a.ndjson", valid=True, line=1, resource_type="Patient", resource_id="p1"
        )
        ok_no_id = StreamRecordResult(file="a.ndjson", valid=True, resource_type="Patient")
        ok_plain = StreamRecordResult(file="a.ndjson", valid=True)
        warn_rec = StreamRecordResult(
            file="a.ndjson",
            valid=True,
            line=2,
            resource_type="Observation",
            resource_id="o1",
            warnings=("BestPractice: missing performer",),
        )
        fail_rec = StreamRecordResult(
            file="a.ndjson",
            valid=False,
            line=3,
            resource_type="Patient",
            resource_id="bad",
            issues=("Structural[gender]: invalid",),
            warnings=("BestPractice: missing narrative",),
        )
        err_line = StreamRecordResult(file="a.ndjson", valid=False, line=4, error="Bad JSON")
        err_file = StreamRecordResult(file="a.ndjson", valid=False, error="Unreadable")

        assert format_stream_record(ok_rec, "text") == "OK a.ndjson:1 Patient/p1"
        assert format_stream_record(ok_no_id, "text") == "OK a.ndjson Patient"
        assert format_stream_record(ok_plain, "text") == "OK a.ndjson"
        assert format_stream_record(warn_rec, "text").startswith("WARN a.ndjson:2 Observation/o1:")
        fail_text = format_stream_record(fail_rec, "text")
        assert fail_text.startswith("FAIL a.ndjson:3 Patient/bad:")
        assert "[warnings: BestPractice: missing narrative]" in fail_text
        assert format_stream_record(err_line, "text") == "ERROR a.ndjson:4: Bad JSON"
        assert format_stream_record(err_file, "text") == "ERROR a.ndjson: Unreadable"

        # JSON NDJSON
        parsed_warn = json.loads(format_stream_record(warn_rec, "json"))
        assert parsed_warn["warnings"] == ["BestPractice: missing performer"]
        parsed_fail = json.loads(format_stream_record(fail_rec, "json"))
        assert parsed_fail["valid"] is False
        assert parsed_fail["issues"] == ["Structural[gender]: invalid"]
        parsed_err = json.loads(format_stream_record(err_line, "json"))
        assert parsed_err["error"] == "Bad JSON"

        # OperationOutcome NDJSON (all must self-validate as FHIR R4 OperationOutcome)
        for rec in (ok_rec, warn_rec, fail_rec, err_line, err_file):
            oo = json.loads(format_stream_record(rec, "operation-outcome"))
            assert oo["resourceType"] == "OperationOutcome"
            assert validate_resource(oo) == []

        # Unsupported formats rejected
        assert set(STREAM_OUTPUT_FORMATS) == {"text", "json", "operation-outcome"}
        for bad_fmt in ("sarif", "junit", "xml"):
            with pytest.raises(ValueError, match="not supported with --stream"):
                format_stream_record(ok_rec, bad_fmt)

    def test_cli_stream_formats_output_and_exit_codes(
        self, tmp_path: Path, capsys: pytest.CaptureFixture[str]
    ) -> None:
        valid_nd = tmp_path / "valid.ndjson"
        valid_nd.write_text(
            json.dumps(_valid_patient("p1")) + "\n" + json.dumps(_valid_patient("p2")) + "\n",
            encoding="utf-8",
        )
        mixed_nd = tmp_path / "mixed.ndjson"
        mixed_nd.write_text(
            json.dumps(_valid_patient("p1")) + "\n" + json.dumps(_invalid_patient("bad")) + "\n",
            encoding="utf-8",
        )

        # 1. Text stream (all valid -> exit 0)
        assert cli_main([str(valid_nd), "--stream"]) == 0
        out = capsys.readouterr().out.strip().splitlines()
        assert len(out) == 3  # 2 records + 1 summary line
        assert out[0].startswith("OK valid.ndjson:1 Patient/p1")
        assert "Validated 2 resource(s)" in out[-1]

        # 2. JSON NDJSON stream with --parallel (mixed -> exit 1)
        assert cli_main([str(mixed_nd), "--stream", "--json", "--parallel"]) == 1
        json_lines = [json.loads(line) for line in capsys.readouterr().out.strip().splitlines()]
        assert len(json_lines) == 2
        assert json_lines[0]["valid"] is True
        assert json_lines[1]["valid"] is False
        assert json_lines[1]["line"] == 2

        # 3. OperationOutcome NDJSON stream to -o file
        out_file = tmp_path / "stream_oo.ndjson"
        assert (
            cli_main([str(mixed_nd), "--stream", "--operation-outcome", "-o", str(out_file)]) == 1
        )
        oo_lines = [
            json.loads(line) for line in out_file.read_text(encoding="utf-8").strip().splitlines()
        ]
        assert len(oo_lines) == 2
        assert all(oo["resourceType"] == "OperationOutcome" for oo in oo_lines)
        assert all(validate_resource(oo) == [] for oo in oo_lines)

    def test_cli_stream_rejects_summary_only_formats_and_missing_target(
        self, tmp_path: Path, capsys: pytest.CaptureFixture[str]
    ) -> None:
        nd = tmp_path / "ok.ndjson"
        nd.write_text(json.dumps(_valid_patient("p1")) + "\n", encoding="utf-8")
        out_file = tmp_path / "should_not_exist.txt"

        for bad_fmt in ("sarif", "junit"):
            rc = cli_main([str(nd), "--stream", "--format", bad_fmt, "-o", str(out_file)])
            assert rc == 2
            err = capsys.readouterr().err
            assert "--stream is not compatible" in err
            assert not out_file.exists()

        rc_missing = cli_main([str(tmp_path / "nope.ndjson"), "--stream", "-o", str(out_file)])
        assert rc_missing == 2
        assert "Path not found" in capsys.readouterr().err
        assert not out_file.exists()

    def test_cli_stream_stdin_dash_target(
        self, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
    ) -> None:
        fake_stdin = io.StringIO(
            json.dumps(_valid_patient("stdin-1"))
            + "\n"
            + json.dumps(_valid_patient("stdin-2"))
            + "\n"
        )
        monkeypatch.setattr(sys, "stdin", fake_stdin)

        rc = cli_main(["-", "--stream", "--format", "json"])
        assert rc == 0
        lines = [json.loads(line) for line in capsys.readouterr().out.strip().splitlines()]
        assert [(r["file"], r["id"], r["line"], r["valid"]) for r in lines] == [
            ("<stdin>", "stdin-1", 1, True),
            ("<stdin>", "stdin-2", 2, True),
        ]

    def test_cli_stream_file_level_error_and_stream_io_oserror(
        self, tmp_path: Path, capsys: pytest.CaptureFixture[str]
    ) -> None:
        # Corrupt .json file produces a file-level error (line=None) in --stream mode
        bad_json = tmp_path / "corrupt.json"
        bad_json.write_text("{not valid", encoding="utf-8")
        assert cli_main([str(bad_json), "--stream"]) == 1
        out = capsys.readouterr().out
        assert "ERROR corrupt.json:" in out
        assert "Validated 0 resource(s)" in out

        # Stream raising OSError yields a clean error StreamRecordResult
        class _BrokenStream:
            def __iter__(self) -> _BrokenStream:
                return self

            def __next__(self) -> str:
                raise OSError("broken pipe")

            def readline(self) -> str:
                raise OSError("broken pipe")

        recs = list(stream_validate_dataset(_BrokenStream(), file_name="broken.ndjson"))  # type: ignore[arg-type]
        assert len(recs) == 1
        assert recs[0].valid is False
        assert recs[0].line is None
        assert "broken pipe" in (recs[0].error or "")
