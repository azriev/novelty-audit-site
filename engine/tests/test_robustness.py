# -*- coding: utf-8 -*-
"""Robustness tests: отказо-поведение CLI на кривых входах (OWNER-CORE-3).

Контракт: публичный CLI на плохом входе печатает понятное сообщение в stderr,
не падает трейсбеком с внутренними путями и не зависает. Пять дефектов,
найденных robustness-матрицей 2026-12-17 (research/alien-monetize/engine_robustness/),
закрыты здесь тестами:
  - пустой файл     -> было IndexError-трейсбек, стало clean error;
  - не-UTF8 байты   -> было UnicodeDecodeError-трейсбек, стало clean error;
  - битый JSON      -> было JSONDecodeError-трейсбек, стало clean error;
  - JSON без ключей -> было KeyError-трейсбек, стало clean error;
  - --placebo 0/-5  -> было ZeroDivisionError / нечестный placebo 0/-5
                       (passed=True), стало clean error.

Кейсы с приемлемым поведением (лишние колонки, CRLF, одна строка,
гигантские метки когорт, CSV-инъекция, BOM, NaN/пустые ячейки) зафиксированы
как behavioral contract: без краша, вердикт детерминирован. Волна 2
(2026-12-17, engine_robustness2) перевела три «приемлемых» поведения в
явные ошибки/варнинги — их новые контракты залочены в test_robustness2.py:
  - 0 строк данных     -> было тихий FAIL-вердикт, стало clean error exit 2 (N1);
  - дубликаты item     -> было двойной учёт веса, стало clean error exit 2 (N5);
  - булево "2"/-1/1.5  -> было молчаливое False, стало clean error exit 2 (N3);
  - BOM срезается тихо, пустые/NaN ячейки -> False + warning в stderr (N2/N4).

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

BASE = ["run", "--t0", "vocab-synth-2026-12-16",
        "--date", "2026-12-16", "--seed", "20260301"]

HEADER = "item\tcohort\tselected\ttagged\n"
ROWS = ("a1\tA\t1\t1\na2\tA\t1\t1\na3\tA\t1\t0\n"
        "b1\tB\t1\t1\nb2\tB\t1\t1\nb3\tB\t1\t0\n"
        "c1\tC\t1\t0\nc2\tC\t0\t1\n")
GOOD = HEADER + ROWS

BAD = ("Traceback (most recent call last):", '  File "',
       "alien_audit.py", "site-packages")


def _run_cli(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, "-X", "utf8",
                           str(ENGINE / "alien_audit.py"), *args],
                          capture_output=True, text=True, encoding="utf-8",
                          errors="replace", cwd=ENGINE)


def _no_traceback(proc: subprocess.CompletedProcess) -> bool:
    blob = (proc.stdout or "") + (proc.stderr or "")
    return not any(marker in blob for marker in BAD[:2])


class RobustnessCaseMixin:
    """Хелпер: запись кейса во временный файл и прогон CLI."""

    def _case(self, tmp: str, name: str, data: bytes) -> str:
        p = Path(tmp) / name
        p.write_bytes(data)
        return str(p)

    def _run_input(self, tmp: str, name: str, data: bytes,
                   *extra: str) -> subprocess.CompletedProcess:
        return _run_cli(*BASE, "--input", self._case(tmp, name, data), *extra)


def _verdict(proc: subprocess.CompletedProcess) -> dict:
    return json.loads(proc.stdout)


class TestCleanErrorsOnBadInput(unittest.TestCase, RobustnessCaseMixin):
    """Критические дефекты baseline-матрицы: было crash-traceback -> clean error."""

    def assert_clean(self, proc: subprocess.CompletedProcess, fragment: str):
        self.assertNotEqual(proc.returncode, 0)
        self.assertTrue(_no_traceback(proc),
                        f"traceback leaked:\n{proc.stderr}")
        self.assertIn(fragment, proc.stderr)
        self.assertEqual(proc.stdout, "", "no verdict JSON may be printed on error")

    def test_empty_file_clean_error(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assert_clean(self._run_input(tmp, "empty.tsv", b""), "empty")

    def test_non_utf8_clean_error(self):
        with tempfile.TemporaryDirectory() as tmp:
            data = HEADER.encode("utf-8") + b"\xffitem\tA\t1\t1\n" + ROWS.encode("utf-8")
            self.assert_clean(self._run_input(tmp, "cp1251.tsv", data),
                              "not valid UTF-8")

    def test_broken_json_clean_error(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assert_clean(self._run_input(tmp, "broken.json",
                                              b'[{"item": "a1", '),
                              "not valid JSON")

    def test_json_missing_required_key_clean_error(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assert_clean(self._run_input(
                tmp, "nokeys.json", b'[{"item": "a1", "cohort": "A"}]'),
                "missing required key")

    def test_json_non_object_records_clean_error(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assert_clean(self._run_input(tmp, "scalars.json", b"[1, 2, 3]"),
                              "array of objects")

    def test_json_empty_array_clean_error(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assert_clean(self._run_input(tmp, "empty_arr.json", b"[]"),
                              "non-empty array")

    def test_placebo_zero_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assert_clean(self._run_input(tmp, "g.tsv", GOOD.encode(),
                                              "--placebo", "0"),
                              "--placebo must be a positive integer")

    def test_placebo_negative_rejected(self):
        # До фикса: нечестный verdict с placebo=0/-5 и placebo_pass=True.
        with tempfile.TemporaryDirectory() as tmp:
            self.assert_clean(self._run_input(tmp, "g.tsv", GOOD.encode(),
                                              "--placebo", "-5"),
                              "--placebo must be a positive integer")

    def test_missing_input_file_clean_error(self):
        proc = _run_cli(*BASE, "--input", "definitely_missing_file.tsv")
        self.assert_clean(proc, "not found")


class TestGracefulBehaviorContract(unittest.TestCase, RobustnessCaseMixin):
    """Кейсы с приемлемым поведением: без краша и с детерминированным вердиктом."""

    def _ok(self, proc: subprocess.CompletedProcess) -> dict:
        self.assertTrue(_no_traceback(proc), proc.stderr)
        self.assertIn(proc.returncode, (0, 1))  # 0=PASS, 1=FAIL — не краш-код
        return _verdict(proc)

    def test_header_only_clean_error_not_silent_fail(self):
        # Волна 2 (N1): 0 строк данных -> clean error exit 2, НЕ тихий
        # FAIL-вердикт, выглядящий как честно проведённый анализ.
        with tempfile.TemporaryDirectory() as tmp:
            proc = self._run_input(tmp, "h.tsv", HEADER.encode())
            self.assertEqual(proc.returncode, 2)
            self.assertTrue(_no_traceback(proc), proc.stderr)
            self.assertIn("no data rows", proc.stderr)
            self.assertEqual(proc.stdout, "")

    def test_wrong_columns_clean_error(self):
        with tempfile.TemporaryDirectory() as tmp:
            proc = self._run_input(tmp, "w.tsv",
                                   ("item\tcohort\tsel\ttag\n" + ROWS).encode())
            self.assertNotEqual(proc.returncode, 0)
            self.assertTrue(_no_traceback(proc), proc.stderr)
            self.assertIn("neither a column", proc.stderr)
            self.assertEqual(proc.stdout, "")

    def test_comma_separator_in_tsv_clean_error(self):
        with tempfile.TemporaryDirectory() as tmp:
            proc = self._run_input(tmp, "c.tsv", GOOD.replace("\t", ",").encode())
            self.assertNotEqual(proc.returncode, 0)
            self.assertTrue(_no_traceback(proc), proc.stderr)
            self.assertIn("neither a column", proc.stderr)
            self.assertEqual(proc.stdout, "")

    def test_extra_columns_ignored_stats_match_control(self):
        with tempfile.TemporaryDirectory() as tmp:
            extra = "".join(
                ln.rstrip("\n") + "\tnote\t42\n" for ln in GOOD.splitlines(True))
            v_extra = self._ok(self._run_input(tmp, "extra.tsv", extra.encode()))
            v_ctrl = self._ok(self._run_input(tmp, "ctrl.tsv", GOOD.encode()))
            self.assertEqual(v_extra["per_cohort"], v_ctrl["per_cohort"])
            self.assertEqual(v_extra["verdict"], v_ctrl["verdict"])

    def test_crlf_same_stats_as_control(self):
        with tempfile.TemporaryDirectory() as tmp:
            v_crlf = self._ok(self._run_input(tmp, "crlf.tsv",
                                              GOOD.replace("\n", "\r\n").encode()))
            v_ctrl = self._ok(self._run_input(tmp, "ctrl.tsv", GOOD.encode()))
            self.assertEqual(v_crlf["per_cohort"], v_ctrl["per_cohort"])

    def test_duplicate_rows_rejected_not_double_counted(self):
        # Волна 2 (N5): дубликат item -> clean error exit 2 (раньше каждая
        # строка молча учитывалась дважды и меняла статистику).
        with tempfile.TemporaryDirectory() as tmp:
            proc = self._run_input(tmp, "dup.tsv", (GOOD + GOOD).encode())
            self.assertEqual(proc.returncode, 2)
            self.assertTrue(_no_traceback(proc), proc.stderr)
            self.assertIn("duplicate item", proc.stderr)
            self.assertEqual(proc.stdout, "")

    def test_single_row_single_cohort_fails_min_cohorts(self):
        with tempfile.TemporaryDirectory() as tmp:
            v = self._ok(self._run_input(tmp, "one.tsv",
                                         (HEADER + "a1\tA\t1\t1\n").encode()))
            self.assertEqual(v["verdict"], "FAIL")
            self.assertEqual(v["cohort_pass_count"], 0)
            self.assertEqual(v["cohort_pass_min_required"], 2)

    def test_giant_and_negative_cohort_labels_preserved(self):
        with tempfile.TemporaryDirectory() as tmp:
            data = (HEADER
                    + "a1\t9999999999999999999999999999999\t1\t1\n"
                    + "b1\t-77777777777777777777777\t1\t1\n").encode()
            v = self._ok(self._run_input(tmp, "giant.tsv", data))
            labels = {str(c["cohort"]) for c in v["per_cohort"]}
            self.assertIn("9999999999999999999999999999999", labels)
            self.assertIn("-77777777777777777777777", labels)

    def test_bom_does_not_crash(self):
        with tempfile.TemporaryDirectory() as tmp:
            v = self._ok(self._run_input(tmp, "bom.tsv",
                                         b"\xef\xbb\xbf" + GOOD.encode()))
            self.assertEqual(v["selection_size"], 7)

    def test_csv_injection_cells_treated_as_literal_names(self):
        with tempfile.TemporaryDirectory() as tmp:
            data = (HEADER + "=cmd|' /c calc'!\tA\t1\t1\n"
                    + "+2+2\tB\t1\t1\n@SUM(1,2)\tC\t1\t1\n").encode()
            v = self._ok(self._run_input(tmp, "inj.tsv", data))
            self.assertEqual(v["selection_size"], 3)  # ячейки = имена item, не команды

    def test_unrecognized_flags_explicit_error(self):
        # Волна 2 (N3): "2", "-1", "1.5" — больше НЕ молчаливое False, а
        # clean error с указанием значения/колонки/строки (см. также
        # test_robustness2.TestN3BooleanValues). Явные falsy ("0", "false")
        # по-прежнему False без ошибки.
        with tempfile.TemporaryDirectory() as tmp:
            proc = self._run_input(tmp, "neg.tsv",
                                   HEADER.encode() +
                                   b"a1\tA\t-1\t1\na2\tA\t1.5\t0.0\na3\tA\t2\t-3\n"
                                   b"b1\tB\t1\t1\nb2\tB\t1\t1\n")
            self.assertEqual(proc.returncode, 2)
            self.assertIn("unrecognized boolean value", proc.stderr)
            self.assertEqual(proc.stdout, "")

    def test_nan_and_empty_cells_no_crash(self):
        with tempfile.TemporaryDirectory() as tmp:
            data = ("item\tcohort\tselected\ttagged\n"
                    "a1\tA\t\t1\na2\tA\tNaN\t\na3\t\t1\t0\n\tA\t1\t1\n"
                    "b1\tB\t1\t1\nb2\tB\t1\t1\n").encode()
            v = self._ok(self._run_input(tmp, "nan.tsv", data))
            self.assertEqual(v["verdict"], "FAIL")


if __name__ == "__main__":
    unittest.main()
