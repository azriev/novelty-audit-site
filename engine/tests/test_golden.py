# -*- coding: utf-8 -*-
"""golden/nu/v1 reproducibility + CLI selftest (порт tests/test_golden.py
форка #11, адаптирован на самодостаточный engine/alien_audit.py).

Golden contract (golden/nu/v1/MANIFEST.md): rerunning
  alien_audit.py run --input golden_input.tsv --t0 vocab-synth-2026-12-16
      --date 2026-12-16 --seed 20260301
must reproduce expected_verdict.json; all fields identical EXCEPT run_utc.

Float tolerance note (measured 2026-12-16, agent B; актуально и для порта):
без scipy enrichment_core идёт по log-gamma fallback; пер-когортные p тогда
отличаются от scipy-значений на уровне 1e-16 relative. F-18 sec.2 предписывает
дифф с допуском, поэтому float сравниваются с rel_tol 1e-9; всё остальное —
точно.

Runner (только stdlib): python -m unittest discover -s tests -v  (cwd = engine/)
"""
from __future__ import annotations

import json
import math
import subprocess
import sys
import unittest
from pathlib import Path

ENGINE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ENGINE))

import alien_audit as aa  # noqa: E402

INPUT = aa.GOLDEN_INPUT
EXPECTED = aa.GOLDEN_EXPECTED

GOLDEN_ARGS = ["run", "--input", str(INPUT),
               "--t0", "vocab-synth-2026-12-16",
               "--date", "2026-12-16", "--seed", "20260301"]


def _run_cli(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, "-X", "utf8", str(ENGINE / "alien_audit.py"),
                           *args],
                          capture_output=True, text=True, encoding="utf-8",
                          cwd=ENGINE)


def _deep_equal(got, exp, path: str = "") -> list[str]:
    """Exact equality, except floats compared with rel tol 1e-9."""
    diffs = []
    if isinstance(got, float) and isinstance(exp, float):
        if not math.isclose(got, exp, rel_tol=1e-9, abs_tol=1e-12):
            diffs.append(f"{path}: got {got!r}, expected {exp!r}")
        return diffs
    if isinstance(got, dict) and isinstance(exp, dict):
        for k in sorted(set(got) | set(exp)):
            if k == "run_utc":  # MANIFEST-sanctioned diff
                continue
            if k not in got or k not in exp:
                diffs.append(f"{path}.{k}: missing in "
                             f"{'got' if k not in got else 'expected'}")
            else:
                diffs += _deep_equal(got[k], exp[k], f"{path}.{k}")
        return diffs
    if isinstance(got, list) and isinstance(exp, list):
        if len(got) != len(exp):
            diffs.append(f"{path}: list length {len(got)} != {len(exp)}")
        for i, (g, e) in enumerate(zip(got, exp)):
            diffs += _deep_equal(g, e, f"{path}[{i}]")
        return diffs
    if got != exp:
        diffs.append(f"{path}: got {got!r}, expected {exp!r}")
    return diffs


class TestGoldenNuV1(unittest.TestCase):
    def test_input_file_unchanged(self):
        """golden input.tsv SHA-256 pin from MANIFEST.md (LF-normalized).

        Пин — по LF-нормализованному содержимому (правило корпуса): raw CRLF
        чекоут даёт B217F312..., LF-контракт — FA430B11... (измерено в corpus).
        """
        self.assertEqual(aa.sha256_file_lf(INPUT).upper(),
                         "FA430B11BBC7E088EF67D74A8BE82F52A7939E4329A46EF6BBAF9A001B3A05A7")

    def test_expected_artifact_unchanged(self):
        """SHA-256 эталон-артефакта (байты файла, UTF-16 LE с BOM) = 53CED888..."""
        import hashlib
        h = hashlib.sha256(EXPECTED.read_bytes()).hexdigest().upper()
        self.assertEqual(h,
                         "53CED8886D88EECD85603FB18D0C9F0A639E025E42A61E7C526D797FDD2409EC")

    def test_input_shape_61_lines(self):
        """CANON №14: 60 строк данных = 61 строка файла с заголовком."""
        n = len(INPUT.read_text(encoding="utf-8").replace("\r\n", "\n")
                 .rstrip("\n").splitlines())
        self.assertEqual(n, 61)

    def test_golden_reproduces(self):
        self.assertTrue(EXPECTED.exists(), f"missing {EXPECTED}")
        proc = _run_cli(*GOLDEN_ARGS)
        self.assertEqual(proc.returncode, 1,
                         "golden verdict is FAIL -> exit 1; got "
                         f"{proc.returncode}, stderr={proc.stderr}")
        got = json.loads(proc.stdout)
        # эталон хранится в UTF-16 LE (f33 sec.1 finding)
        exp = json.loads(EXPECTED.read_bytes().decode("utf-16"))
        self.assertEqual(got["verdict"], "FAIL")
        diffs = _deep_equal(got, exp, "verdict")
        self.assertEqual(diffs, [], "\n".join(diffs))


class TestCliSelftest(unittest.TestCase):
    def test_selftest_pass(self):
        """alien_audit selftest: все канон-пины и число-сверки зелёные."""
        proc = _run_cli("selftest")
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
        out = json.loads(proc.stdout)
        self.assertTrue(out["selftest_passed"])
        self.assertTrue(out["verdict_match"])
        self.assertEqual(out["z_cohort_A"], 2.615)
        self.assertEqual(out["EF_cohort_A"], 1.6)
        self.assertEqual((out["placebo_hits"], out["placebo_n"]), (0, 200))
        self.assertTrue(out["verdict_fields_match"])
        self.assertTrue(out["core_self_test_passed"])

    def test_selftest_deterministic(self):
        """Два прогона selftest подряд дают одинаковые числа (кроме run_utc)."""
        a = json.loads(_run_cli("selftest").stdout)
        b = json.loads(_run_cli("selftest").stdout)
        a.pop("run_utc"), b.pop("run_utc")
        self.assertEqual(a, b)


if __name__ == "__main__":
    unittest.main()
