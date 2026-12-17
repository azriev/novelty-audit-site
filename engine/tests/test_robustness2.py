# -*- coding: utf-8 -*-
"""Robustness wave 2 (OWNER-CORE-3, зона engine_robustness2): некритические
дефекты N1-N5 из robustness_report.md §5 (engine_robustness/), закрытые
2026-12-17. Каждый пункт залочен тестом:

  N1: 0 строк данных (только заголовок / заголовок + пустые строки) ->
      clean error, exit 2 (было: тихий FAIL-вердикт, выглядящий как
      честно проведённый анализ);
  N2: UTF-8 BOM срезается как артефакт кодировки — консистентно с
      CRLF-толерантностью (там тоже тихая нормализация); статистика
      равна контролю без BOM, в т.ч. когда cohort — первая колонка;
  N3: непонятное булево значение ("2", "-1", "1.5") -> clean error с
      значением/колонкой/строкой (было: молчаливое False);
  N4: пустые/NaN ячейки булевых колонок -> False с агрегированным
      warning в stderr; пустая метка когорты -> warning (не молча);
  N5: дубликаты item -> clean error с номерами строк (было: молчаливый
      двойной учёт веса); авто-разрешение (keep first/last) отвергнуто
      как произвольная тихая правка данных;
  + exit-семантика: 0 = PASS/selftest OK, 1 = вердикт FAIL,
    2 = ошибка входа/использования;
  + N601: в report.md нет дубля слова ("порт порт").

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
BOM = b"\xef\xbb\xbf"


def _run_cli(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, "-X", "utf8",
                           str(ENGINE / "alien_audit.py"), *args],
                          capture_output=True, text=True, encoding="utf-8",
                          errors="replace", cwd=ENGINE)


def _run_input(tmp: str, name: str, data: bytes,
               *extra: str) -> subprocess.CompletedProcess:
    p = Path(tmp) / name
    p.write_bytes(data)
    return _run_cli(*BASE, "--input", str(p), *extra)


def _verdict(proc: subprocess.CompletedProcess) -> dict:
    return json.loads(proc.stdout)


class TestExitCodeSemantics(unittest.TestCase):
    """Контракт exit-кодов: 0=PASS, 1=FAIL-вердикт, 2=ошибка входа/использования."""

    def test_pass_control_exit_0(self):
        # Канон PASS-контроль (из engine_robustness/cases/case_20):
        # 2 когорты X/Y по 40, k=5 из K=10 в каждой, z=4.088.
        row = "{it}\t{c}\t{s}\t{t}\n"
        rows = []
        for c in ("X", "Y"):
            for i in range(1, 41):
                sel = 1 if i <= 5 else 0
                tag = 1 if i <= 10 else 0
                rows.append(row.format(it=f"i{i}_{c}", c=c, s=sel, t=tag))
        with tempfile.TemporaryDirectory() as tmp:
            proc = _run_input(tmp, "pass.tsv", (HEADER + "".join(rows)).encode())
            self.assertEqual(proc.returncode, 0, proc.stderr)
            v = _verdict(proc)
            self.assertEqual(v["verdict"], "PASS")
            self.assertEqual(v["cohort_pass_count"], 2)
            self.assertEqual((v["placebo_hits"], v["placebo_n"]), (0, 200))

    def test_fail_verdict_exit_1(self):
        with tempfile.TemporaryDirectory() as tmp:
            proc = _run_input(tmp, "fail.tsv", GOOD.encode())
            self.assertEqual(proc.returncode, 1)
            self.assertEqual(_verdict(proc)["verdict"], "FAIL")

    def test_input_error_exit_2_not_confused_with_fail(self):
        # Ошибка входа должна отличаться по коду от честного FAIL-вердикта.
        with tempfile.TemporaryDirectory() as tmp:
            proc = _run_input(tmp, "bad.tsv",
                              ("item\tcohort\tsel\ttag\n" + ROWS).encode())
            self.assertEqual(proc.returncode, 2)
            self.assertEqual(proc.stdout, "", "no verdict JSON on input error")

    def test_argparse_usage_error_exit_2(self):
        proc = _run_cli("run", "--t0", "x")
        self.assertEqual(proc.returncode, 2)


class TestN1NoDataRows(unittest.TestCase):
    """N1: 0 строк данных — clean error exit 2, не тихий FAIL-вердикт."""

    def test_header_only_clean_error(self):
        with tempfile.TemporaryDirectory() as tmp:
            proc = _run_input(tmp, "h.tsv", HEADER.encode())
            self.assertEqual(proc.returncode, 2)
            self.assertIn("no data rows", proc.stderr)
            self.assertEqual(proc.stdout, "")

    def test_header_plus_blank_lines_clean_error(self):
        with tempfile.TemporaryDirectory() as tmp:
            proc = _run_input(tmp, "hb.tsv", HEADER.encode() + b"\n\n")
            self.assertEqual(proc.returncode, 2)
            self.assertIn("no data rows", proc.stderr)

    def test_single_line_without_header_clean_error(self):
        with tempfile.TemporaryDirectory() as tmp:
            proc = _run_input(tmp, "one.tsv", b"a1\tA\t1\t1\n")
            self.assertEqual(proc.returncode, 2)
            self.assertIn("no data rows", proc.stderr)

    def test_json_empty_array_exit_2(self):
        with tempfile.TemporaryDirectory() as tmp:
            proc = _run_input(tmp, "e.json", b"[]")
            self.assertEqual(proc.returncode, 2)
            self.assertIn("non-empty array", proc.stderr)


class TestN2BomStripped(unittest.TestCase):
    """N2: BOM срезается тихо (консистентно с CRLF-толерантностью)."""

    def test_bom_stats_equal_control(self):
        with tempfile.TemporaryDirectory() as tmp:
            v_bom = _verdict(_run_input(tmp, "bom.tsv", BOM + GOOD.encode()))
            v_ctrl = _verdict(_run_input(tmp, "ctrl.tsv", GOOD.encode()))
            self.assertEqual(v_bom["per_cohort"], v_ctrl["per_cohort"])
            self.assertEqual(v_bom["selection_size"], v_ctrl["selection_size"])

    def test_bom_with_cohort_first_column_parses(self):
        # Старое поведение: путаное отклонение ['\ufeffcohort', ...].
        data = BOM + b"cohort\titem\tselected\ttagged\nA\ta1\t1\t1\nB\tb1\t1\t1\n"
        with tempfile.TemporaryDirectory() as tmp:
            v = _verdict(_run_input(tmp, "bom_c.tsv", data))
            self.assertEqual({c["cohort"] for c in v["per_cohort"]}, {"A", "B"})

    def test_bom_json_detected(self):
        # BOM перед "[" не должен ломать распознавание JSON-формата.
        with tempfile.TemporaryDirectory() as tmp:
            data = BOM + b'[{"item": "a1", "cohort": "A", "selected": 1, "tagged": 1}]'
            v = _verdict(_run_input(tmp, "bom.json", data))
            self.assertEqual(v["selection_size"], 1)


class TestN3BooleanValues(unittest.TestCase):
    """N3: непонятное булево значение — явная ошибка, не молчаливое False."""

    def test_unrecognized_value_clean_error_names_value_column_row(self):
        with tempfile.TemporaryDirectory() as tmp:
            proc = _run_input(tmp, "v.tsv",
                              (HEADER + "a1\tA\t2\t1\n").encode())
            self.assertEqual(proc.returncode, 2)
            self.assertIn("'2'", proc.stderr)
            self.assertIn("'selected'", proc.stderr)
            self.assertIn("data row 1", proc.stderr)
            self.assertEqual(proc.stdout, "")

    def test_unrecognized_negative_and_fractional(self):
        for cell in ("-1", "1.5", "да", "0.0"):
            with tempfile.TemporaryDirectory() as tmp:
                proc = _run_input(tmp, "v.tsv",
                                  (HEADER + f"a1\tA\t{cell}\t1\n").encode())
                self.assertEqual(proc.returncode, 2, cell)
                self.assertIn("unrecognized boolean value", proc.stderr)

    def test_explicit_truthy_falsy_accepted(self):
        data = (HEADER + "a1\tA\t 1 \tTRUE\na2\tA\tYes\ty\n"
                "b1\tB\t0\tfalse\nb2\tB\tNo\tf\n")
        with tempfile.TemporaryDirectory() as tmp:
            v = _verdict(_run_input(tmp, "ok.tsv", data.encode()))
            self.assertEqual(v["selection_size"], 2)  # только a1, a2

    def test_json_numeric_bool_2_rejected_bool_and_0_1_accepted(self):
        with tempfile.TemporaryDirectory() as tmp:
            proc = _run_input(tmp, "n.json",
                              b'[{"item": "a", "cohort": "A", "selected": 2, "tagged": 1}]')
            self.assertEqual(proc.returncode, 2)
            self.assertIn("unrecognized boolean value '2'", proc.stderr)
            v = _verdict(_run_input(
                tmp, "ok.json",
                b'[{"item": "a", "cohort": "A", "selected": 1, "tagged": 0},'
                b'{"item": "b", "cohort": "B", "selected": true, "tagged": false}]'))
            self.assertEqual(v["selection_size"], 2)  # a (1) и b (true) selected


class TestN4EmptyCellsWarned(unittest.TestCase):
    """N4: пустые/NaN ячейки и пустые метки когорт — не молча."""

    def test_empty_and_nan_cells_coerced_false_with_warning(self):
        data = (HEADER + "a1\tA\t\t1\na2\tA\tNaN\t\nb1\tB\t1\t1\n")
        with tempfile.TemporaryDirectory() as tmp:
            proc = _run_input(tmp, "nan.tsv", data.encode())
            self.assertIn(proc.returncode, (0, 1))  # не ошибка входа
            self.assertIn("warning:", proc.stderr)
            self.assertIn("empty/NaN cell(s)", proc.stderr)
            self.assertIn("treated as False", proc.stderr)
            self.assertIn("3 empty/NaN cell(s)", proc.stderr)  # агрегированный счётчик
            self.assertEqual(_verdict(proc)["selection_size"], 1)  # только b1

    def test_empty_cohort_label_warned(self):
        data = HEADER + "a1\t\t1\t1\nb1\tB\t1\t1\n"
        with tempfile.TemporaryDirectory() as tmp:
            proc = _run_input(tmp, "ec.tsv", data.encode())
            self.assertIn(proc.returncode, (0, 1))
            self.assertIn("empty cohort label", proc.stderr)
            self.assertIn("cohort ''", proc.stderr)

    def test_json_missing_tagged_key_is_documented_default_no_warning(self):
        # Отсутствующий ключ tagged — задокументированный дефолт (False),
        # а не потерянная ячейка: warning не нужен.
        with tempfile.TemporaryDirectory() as tmp:
            proc = _run_input(tmp, "opt.json",
                              b'[{"item": "a", "cohort": "A", "selected": 1}]')
            self.assertIn(proc.returncode, (0, 1))
            self.assertNotIn("warning:", proc.stderr)


class TestN5DuplicatesRejected(unittest.TestCase):
    """N5: дубликаты item — clean error, не молчаливый двойной учёт."""

    def test_duplicate_rows_clean_error(self):
        with tempfile.TemporaryDirectory() as tmp:
            proc = _run_input(tmp, "dup.tsv", (GOOD + GOOD).encode())
            self.assertEqual(proc.returncode, 2)
            self.assertIn("duplicate item", proc.stderr)
            self.assertIn("deduplicate", proc.stderr)
            self.assertEqual(proc.stdout, "")

    def test_duplicate_message_names_both_rows(self):
        with tempfile.TemporaryDirectory() as tmp:
            proc = _run_input(tmp, "dup.tsv",
                              (HEADER + "a1\tA\t1\t1\nb1\tB\t1\t1\n"
                               + "a1\tA\t0\t0\n").encode())
            self.assertEqual(proc.returncode, 2)
            self.assertIn("'a1'", proc.stderr)
            self.assertIn("row 3 repeats data row 1", proc.stderr)

    def test_duplicate_in_json_clean_error(self):
        with tempfile.TemporaryDirectory() as tmp:
            proc = _run_input(
                tmp, "dup.json",
                b'[{"item": "a", "cohort": "A", "selected": 1, "tagged": 1},'
                b'{"item": "a", "cohort": "B", "selected": 0, "tagged": 0}]')
            self.assertEqual(proc.returncode, 2)
            self.assertIn("duplicate item 'a'", proc.stderr)

    def test_unique_items_still_accepted(self):
        with tempfile.TemporaryDirectory() as tmp:
            proc = _run_input(tmp, "ok.tsv", GOOD.encode())
            self.assertIn(proc.returncode, (0, 1))


class TestReportWordDuplication(unittest.TestCase):
    """N601: в сгенерированном report.md нет дубля слова («порт порт»)."""

    def test_no_double_word_in_report_tool_line(self):
        items, sel, tag, cids = aa.load_input(
            str(aa.GOLDEN_INPUT), "cohort", "selected", "tagged")
        args = type("A", (), {"q": aa.Q_FDR, "z_threshold": aa.Z_THRESHOLD,
                              "min_cohorts": aa.MIN_COHORTS,
                              "placebo": aa.N_PLACEBO, "seed": 1,
                              "t0": "t", "date": "2026-12-17"})()
        block, results, inv = aa.execute_run(items, sel, tag, cids, args)
        report = aa.build_report(block, results, inv,
                                 Path(aa.GOLDEN_INPUT), "sha", args)
        self.assertNotIn("порт порт", report)
        tool_line = next(l for l in report.splitlines() if "Инструмент:" in l)
        self.assertIn("(порт enrichment-движка", tool_line)


if __name__ == "__main__":
    unittest.main()
