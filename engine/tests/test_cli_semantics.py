# -*- coding: utf-8 -*-
"""t0-semantics + k_count_threshold CLI tests (порт tests/test_cli_t0.py
форка #11; проверка rr_validate через pyyaml заменена строковыми проверками
эмитируемого YAML — движок держит зависимость stdlib+numpy).

f33 sec.4 residuals fixed here and locked by these tests:
  - protocol.t0 (--registry-t0) != --date (T1 run date); writing a registry
    record without an explicit --registry-t0 must fail loudly;
  - params.k_count_threshold must never be a 0 placeholder: domain=ngram
    defaults to 10 (F-28 fix), other domains require an explicit value;
  - a generated skeleton must carry a recomputable content_hash and a
    separate run-facts results artifact (F-18 §47-50).

Runner (только stdlib): python -m unittest discover -s tests -v  (cwd = engine/)
"""
from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ENGINE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ENGINE))

import alien_audit as aa  # noqa: E402

INPUT = str(aa.GOLDEN_INPUT)
BASE = ["run", "--input", INPUT, "--t0", "vocab-synth-2026-12-16",
        "--date", "2026-12-16", "--seed", "20260301"]


def _run_cli(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, "-X", "utf8",
                           str(ENGINE / "alien_audit.py"), *args],
                          capture_output=True, text=True, encoding="utf-8",
                          cwd=ENGINE)


class TestT0Semantics(unittest.TestCase):
    def test_registry_out_without_registry_t0_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = str(Path(tmp) / "sk.yaml")
            proc = _run_cli(*BASE, "--registry-out", out)
            self.assertNotEqual(proc.returncode, 0)
            self.assertIn("--registry-t0", proc.stderr)
            self.assertIn("--date", proc.stderr)
            self.assertFalse(Path(out).exists(),
                             "no record may be written without protocol.t0")

    def test_registry_t0_distinct_from_date_in_record(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = str(Path(tmp) / "sk.yaml")
            proc = _run_cli(*BASE, "--registry-out", out, "--registry-t0", "1920")
            self.assertTrue(Path(out).exists(), proc.stderr)
            text = Path(out).read_text(encoding="utf-8")
            self.assertIn("  t0: 1920", text)
            self.assertIn('t0_vocab: "vocab-synth-2026-12-16"', text)
            self.assertIn('record_id: "RR-2026-1920"', text)
            # dictionary_frozen_at дефолтится к --date, но НЕ к t0
            self.assertIn('dictionary_frozen_at: "2026-12-16"', text)

    def test_record_id_slug_uses_t0_not_date(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = str(Path(tmp) / "sk.yaml")
            _run_cli(*BASE, "--registry-out", out, "--registry-t0", "1969 07")
            text = Path(out).read_text(encoding="utf-8")
            self.assertIn('record_id: "RR-2026-1969-07"', text)


class TestKCountThreshold(unittest.TestCase):
    def test_ngram_default_is_ten(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = str(Path(tmp) / "sk.yaml")
            _run_cli(*BASE, "--registry-out", out, "--registry-t0", "1920",
                     "--registry-domain", "ngram")
            text = Path(out).read_text(encoding="utf-8")
            self.assertIn("  k_count_threshold: 10", text)

    def test_non_ngram_without_threshold_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = str(Path(tmp) / "sk.yaml")
            proc = _run_cli(*BASE, "--registry-out", out,
                            "--registry-t0", "2020",
                            "--registry-domain", "uspto")
            self.assertNotEqual(proc.returncode, 0)
            self.assertIn("k-count-threshold", proc.stderr)
            self.assertFalse(Path(out).exists())

    def test_explicit_threshold_respected(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = str(Path(tmp) / "sk.yaml")
            _run_cli(*BASE, "--registry-out", out, "--registry-t0", "2020",
                     "--registry-domain", "uspto",
                     "--registry-k-count-threshold", "2")
            text = Path(out).read_text(encoding="utf-8")
            self.assertIn("  k_count_threshold: 2", text)


class TestSkeletonEndToEnd(unittest.TestCase):
    def test_generated_skeleton_content_hash_recomputes(self):
        """content_hash скелета пересчитывается по правилу (body минус
        comments/content_hash/created_utc) — анти-Goodhart f18 sec.3.2."""
        with tempfile.TemporaryDirectory() as tmp:
            out = str(Path(tmp) / "sk.yaml")
            proc = _run_cli(*BASE, "--registry-out", out,
                            "--registry-t0", "1920",
                            "--registry-domain", "ngram",
                            "--registry-corpus-source", "google-books-ngram-v2",
                            "--registry-snapshot-id", "eng-20200217",
                            "--registry-g-star", "frozen-list:test",
                            "--registry-nu-proxy", "test-proxy",
                            "--registry-cohorts-desc", "decades 1920-1970")
            self.assertTrue(Path(out).exists(), proc.stderr)
            body = Path(out).read_text(encoding="utf-8")
            pinned = [ln for ln in body.splitlines()
                      if ln.lstrip().startswith("content_hash:")][0]
            pinned_hash = pinned.split("sha256:", 1)[1].strip().strip('"')
            recomputed = aa._content_hash(body)
            self.assertEqual(pinned_hash, recomputed)
            # results artifact написан рядом и содержит run-facts
            results = Path(str(out).rsplit(".", 1)[0] + ".results.yaml")
            self.assertTrue(results.exists())
            rtext = results.read_text(encoding="utf-8")
            self.assertIn('verdict: "FAIL"', rtext)
            self.assertIn('record_ref: "RR-2026-1920"', rtext)
            self.assertIn("golden_input.tsv", rtext)

    def test_run_json_verdict_unchanged(self):
        """Backward compatibility: run JSON keys stable (f33 contract)."""
        proc = _run_cli(*BASE)
        got = json.loads(proc.stdout)
        for key in ("q_fdr", "cohort_pass_count", "is_hit", "placebo_rate",
                    "placebo_pass", "per_cohort", "verdict", "t0_vocab",
                    "date_fixed", "run_utc", "selection_size"):
            self.assertIn(key, got)

    def test_run_writes_out_dir_artifacts(self):
        """--out-dir: report.md + verdict.json + manifest.json, sha в манифесте
        совпадает с фактическим содержимым."""
        import hashlib
        with tempfile.TemporaryDirectory() as tmp:
            out_dir = Path(tmp) / "artifacts"
            proc = _run_cli(*BASE, "--out-dir", str(out_dir))
            self.assertEqual(proc.returncode, 1)  # golden FAIL
            for name in ("report.md", "verdict.json", "manifest.json"):
                self.assertTrue((out_dir / name).exists(), name)
            manifest = json.loads((out_dir / "manifest.json")
                                  .read_text(encoding="utf-8"))
            for name, pin in manifest["outputs_sha256_lf"].items():
                h = hashlib.sha256((out_dir / name).read_text(encoding="utf-8")
                                   .replace("\r\n", "\n").encode("utf-8")).hexdigest()
                self.assertEqual(h, pin, name)
            self.assertEqual(manifest["verdict_summary"]["verdict"], "FAIL")
            self.assertEqual(manifest["input_sha256_lf"].upper(),
                             aa.GOLDEN_INPUT_SHA256)


if __name__ == "__main__":
    unittest.main()
