#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""alien_audit — самодостаточный CLI аудита обогащения (hypergeometric enrichment
+ BH-FDR + когортный блокинг + placebo). Публичный порт статистического движка
из исследовательского форка; golden-кейс и его канон-манифест — в sample_data/.

Зависимости: Python 3.12+, numpy. scipy ОПЦИОНАЛЕН (без него гипергеометрия
идёт по log-gamma fallback; пер-когортные p при этом отличаются на уровне
~1e-16 relative — замерено и задокументировано в golden MANIFEST).

Команды:
  selftest   — прогон golden-кейса (60 строк данных) + planted-signal self-test
               статистического ядра. Ожидаемые канон-числа зашиты и сверяются:
               verdict FAIL, z=2.615 (когорты A и B), EF=1.6, placebo 0/200,
               SHA-256 входа FA430B11..., SHA-256 эталон-артефакта 53CED888...
  run        — произвольный датасет формата (item, cohort, selected, tagged):
               TSV/CSV/JSON -> verdict JSON на stdout + (с --out-dir) отчёт
               report.md, verdict.json и manifest.json.

Exit-коды: 0 = PASS/selftest OK, 1 = вердикт FAIL, 2 = ошибка входа или
использования (чистое сообщение в stderr, без трейсбека).

Честная рамка (не удалять): формула v3 «перепредставленность против
замороженного chance в датированных фиксациях» НЕ валидирована. Этот инструмент
продаёт методологию и прозрачность (замороженные параметры, sha256, placebo) —
не предсказания. Вердикт PASS/FAIL — свойство зафиксированных порогов
(z_min=3.0, >=2 когорты, placebo rate <=5%), а не утверждение о рынке.

Статистические имена (канон-соглашение): mu (co-occurrence) и nu
(комплемент-дефицит) — две меры формулы v3. В ЭТОМ движке реализован только
nu-прокси: z-гейт обогащения (канон-поле protocol.nu_proxy реестра F-18).
mu_baseline в выводе — математическое ожидание гипергеометрии (случайный
бейзлайн со-встречаемости), это НЕ каноническая mu v3; полная пара mu/nu здесь
не вычисляется.

Источник порта: статистическое ядро и CLI исследовательского форка
(enrichment_core.py + cli.py); golden-канон: golden/nu/v1
(манифест — sample_data/golden_MANIFEST.md).
"""
from __future__ import annotations

import argparse
import csv
import datetime as _dt
import hashlib
import json
import math
import re
import sys
import types
from dataclasses import dataclass
from pathlib import Path


def _fail(msg: str) -> None:
    """Clean input/usage error: one-line message to stderr, exit code 2.

    Exit-семантика CLI: 0 = PASS/selftest OK, 1 = честный FAIL-вердикт,
    2 = ошибка входа/использования. Ошибка входа не должна быть неотличима
    от честного FAIL-вердикта по коду возврата (robustness wave 2, N1-N5).
    """
    print(msg, file=sys.stderr)
    raise SystemExit(2)


try:
    import numpy as np
except ImportError:  # pragma: no cover
    _fail("error: alien_audit: требуется numpy (pip install numpy). "
          "Остальное — stdlib.")

try:
    from scipy.stats import hypergeom as _scipy_hypergeom

    HAVE_SCIPY = True
except ImportError:  # pragma: no cover - exercised only without scipy
    HAVE_SCIPY = False

__version__ = "0.1.0"  # версия релиза пакета (см. CHANGELOG.md)
ENGINE_VERSION = "1.0.0"
PORT_SOURCE = "порт enrichment-движка исследовательского форка (enrichment_core.py + cli.py)"

DEFAULT_COHORT_COL = "cohort"
DEFAULT_SELECTED_COL = "selected"
DEFAULT_TAGGED_COL = "tagged"

Q_FDR = 0.05
Z_THRESHOLD = 3.0
MIN_COHORTS = 2
N_PLACEBO = 200
PLACEBO_MAX_RATE = 0.05

# F-18 params.k_count_threshold default for domain=ngram (F-28 fix), as in the
# ported CLI: measured on real ngram shards 2-00505/2-00506 (6,751,271 bigrams);
# k=10 keeps ~5-15 partners for a component with ~50-200 pre-t0 bigrams, while
# k>=50 would cut ~73% of pre-t0 bigrams and turn "zero pairs" into a
# threshold artifact, not data.
NGRAM_K_COUNT_THRESHOLD = 10

# ---------------------------------------------------------------------------
# golden/nu/v1 canon (F-021 / F-019; MANIFEST.md pins, LF-normalized hashes)
# ---------------------------------------------------------------------------
GOLDEN_DIR = Path(__file__).resolve().parent / "sample_data"
GOLDEN_INPUT = GOLDEN_DIR / "golden_input.tsv"
GOLDEN_EXPECTED = GOLDEN_DIR / "golden_expected_verdict.json"
GOLDEN_ARGS_T0 = "vocab-synth-2026-12-16"
GOLDEN_ARGS_DATE = "2026-12-16"
GOLDEN_SEED = 20260301
GOLDEN_INPUT_SHA256 = \
    "FA430B11BBC7E088EF67D74A8BE82F52A7939E4329A46EF6BBAF9A001B3A05A7"
GOLDEN_EXPECTED_SHA256 = \
    "53CED8886D88EECD85603FB18D0C9F0A639E025E42A61E7C526D797FDD2409EC"
GOLDEN_DATA_ROWS = 60  # 61 строка файла с заголовком (60 строк данных)
GOLDEN_Z = 2.615
GOLDEN_EF = 1.6
GOLDEN_PLACEBO = (0, 200)

# F-29 §2/f18-registry §1: forbidden non-word chars -> '-' (used by record_id)
_SLUG_RE = re.compile(r"[^A-Za-z0-9-]+")


# ===========================================================================
# ЧАСТЬ 1. Статистическое ядро (порт enrichment_core.py, read-only семантика)
# ===========================================================================
# --------------------------------------------------------------------------
# Hypergeometric survival function P(X >= k) for X ~ Hypergeom(M, K, n)
#   M = population size, K = success items in population, n = draws
# --------------------------------------------------------------------------
def hypergeom_sf(k: int, M: int, K: int, n: int) -> float:
    """P(X >= k), one-sided over-representation p-value."""
    k = int(k)
    M, K, n = int(M), int(K), int(n)
    if k <= 0 or K <= 0 or n <= 0:
        return 1.0
    lo, hi = max(k, 0), min(K, n)
    if lo > hi:
        return 0.0
    if HAVE_SCIPY:
        return float(_scipy_hypergeom.sf(lo - 1, M, K, n))

    # Fallback: direct sum of pmf terms via log-gamma.
    def _lchoose(a: int, b: int) -> float:
        if b < 0 or b > a:
            return -math.inf
        return math.lgamma(a + 1) - math.lgamma(b + 1) - math.lgamma(a - b + 1)

    total = 0.0
    for x in range(lo, hi + 1):
        total += math.exp(
            _lchoose(K, x) + _lchoose(M - K, n - x) - _lchoose(M, n)
        )
    return min(1.0, max(0.0, total))


def hypergeom_baseline(k: int, M: int, K: int, n: int) -> tuple[float, float, float]:
    """Random-baseline mean/std of X ~ Hypergeom(M, K, n) and z = (k - mean)/std.

    mean — это mu_baseline: ожидаемая со-встречаемость при случайном
    размещении при тех же маргиналах. НЕ каноническая mu формулы v3.
    """
    mean = n * K / M
    var = n * (K / M) * (1.0 - K / M) * (M - n) / max(M - 1, 1)
    std = math.sqrt(max(var, 0.0))
    z = (k - mean) / std if std > 0 else 0.0
    return mean, std, z


def enrichment_factor(k: int, n: int, K: int, M: int) -> float:
    """Odds-ratio style EF: (k/n) / (K/M). >1 means enriched."""
    if n <= 0 or K <= 0 or M <= 0:
        return 0.0
    return (k / n) / (K / M)


# --------------------------------------------------------------------------
# Benjamini-Hochberg FDR
# --------------------------------------------------------------------------
def benjamini_hochberg(pvals: np.ndarray, q: float = Q_FDR) -> np.ndarray:
    """Boolean mask of p-values passing BH-FDR at level q."""
    p = np.asarray(pvals, dtype=float)
    m = p.size
    if m == 0:
        return np.zeros(0, dtype=bool)
    order = np.argsort(p, kind="stable")
    ranked = p[order]
    thresholds = np.arange(1, m + 1) * q / m
    passed_sorted = ranked <= thresholds
    # BH step-up: everything below the largest passing rank passes.
    idx = np.nonzero(passed_sorted)[0]
    mask = np.zeros(m, dtype=bool)
    if idx.size:
        cutoff = idx[-1]
        mask[order[: cutoff + 1]] = True
    return mask


# --------------------------------------------------------------------------
# Cohort-level test and combination
# --------------------------------------------------------------------------
@dataclass
class CohortResult:
    cohort: int
    M: int          # population items in cohort
    K: int          # tagged (positive) items in cohort
    n: int          # selected items in cohort
    k: int          # selected AND tagged items in cohort
    ef: float       # enrichment factor
    p: float        # one-sided hypergeometric p-value
    z: float        # z vs random-baseline mean/std (nu-proxy gate)
    bh_pass: bool
    passes: bool    # bh_pass and ef > 1 and z >= Z_THRESHOLD


def cohort_enrichment(
    selected: np.ndarray,
    tagged: np.ndarray,
    cohort_ids: np.ndarray,
    q: float = Q_FDR,
    z_threshold: float = Z_THRESHOLD,
) -> list[CohortResult]:
    """Run the enrichment test per cohort.

    selected/tagged/cohort_ids: boolean/int arrays of equal length over the
    whole population (tagged = the property whose enrichment is being tested).
    """
    selected = np.asarray(selected).astype(bool)
    tagged = np.asarray(tagged).astype(bool)
    cohort_ids = np.asarray(cohort_ids)
    results: list[CohortResult] = []
    for c in np.unique(cohort_ids):
        in_c = cohort_ids == c
        M = int(in_c.sum())
        K = int((tagged & in_c).sum())
        n = int((selected & in_c).sum())
        k = int((selected & tagged & in_c).sum())
        p = hypergeom_sf(k, M, K, n)
        _, _, z = hypergeom_baseline(k, M, K, n)
        ef = enrichment_factor(k, n, K, M)
        results.append(
            CohortResult(int(c), M, K, n, k, ef, p, z, False, False)
        )
    bh = benjamini_hochberg(np.array([r.p for r in results]), q=q)
    for r, bp in zip(results, bh):
        r.bh_pass = bool(bp)
        r.passes = bool(bp and r.ef > 1.0 and r.z >= z_threshold)
    return results


def combine_cohorts(results: list[CohortResult], min_cohorts: int = MIN_COHORTS) -> dict:
    """Combine per-cohort results: count of passing cohorts, require >= min_cohorts."""
    passing = [r for r in results if r.passes]
    return {
        "n_passing_cohorts": len(passing),
        "passing_cohort_ids": [r.cohort for r in passing],
        "min_required": min_cohorts,
        "is_hit": len(passing) >= min_cohorts,
    }


# --------------------------------------------------------------------------
# Placebo
# --------------------------------------------------------------------------
def placebo_rate(
    cohort_sizes: np.ndarray,
    tagged_counts: np.ndarray,
    selection_size: int,
    n_placebo: int = N_PLACEBO,
    seed: int = 0,
    min_cohorts: int = MIN_COHORTS,
) -> dict:
    """Share of random placebo selections (same size) that pass the same criteria.

    cohort_sizes[i], tagged_counts[i]: population size and count of tagged items
    in cohort i. Random selection is drawn uniformly from the whole population.
    Deterministic for a fixed seed (numpy PCG64 default_rng).
    """
    rng = np.random.default_rng(seed)
    cohort_sizes = np.asarray(cohort_sizes, dtype=int)
    tagged_counts = np.asarray(tagged_counts, dtype=int)
    cohort_ids = np.repeat(np.arange(cohort_sizes.size), cohort_sizes)
    tagged = np.zeros(int(cohort_sizes.sum()), dtype=bool)
    pos = 0
    for size, tc in zip(cohort_sizes, tagged_counts):
        if tc > 0:
            tagged[pos : pos + size][rng.permutation(size)[:tc]] = True
        pos += size
    hits = 0
    for _ in range(n_placebo):
        sel = np.zeros(tagged.size, dtype=bool)
        sel[rng.permutation(tagged.size)[:selection_size]] = True
        res = cohort_enrichment(sel, tagged, cohort_ids, z_threshold=Z_THRESHOLD)
        if combine_cohorts(res, min_cohorts)["is_hit"]:
            hits += 1
    rate = hits / n_placebo
    return {
        "n_placebo": n_placebo,
        "hits": hits,
        "rate": rate,
        "passed": rate <= PLACEBO_MAX_RATE,
        "max_allowed": PLACEBO_MAX_RATE,
    }


# --------------------------------------------------------------------------
# Synthetic self-test (planted signal; F-017: 3/3 cohorts + placebo 0/200)
# --------------------------------------------------------------------------
def self_test(seed: int = 20260301) -> dict:
    """Plant a true enriched selection in a synthetic population and verify:
    (1) the pipeline detects the planted cohorts, (2) placebo rate <= 5%.
    """
    rng = np.random.default_rng(seed)
    n_cohorts, cohort_size = 50, 100
    planted_cohorts = [0, 1, 2]
    tagged_frac_planted, tagged_frac_bg = 0.30, 0.05

    cohort_ids = np.repeat(np.arange(n_cohorts), cohort_size)
    tagged = np.zeros(n_cohorts * cohort_size, dtype=bool)
    for c in range(n_cohorts):
        frac = tagged_frac_planted if c in planted_cohorts else tagged_frac_bg
        n_tag = int(round(frac * cohort_size))
        sl = slice(c * cohort_size, (c + 1) * cohort_size)
        tagged[sl][rng.permutation(cohort_size)[:n_tag]] = True

    # Plant the selection: 20 tagged + 5 untagged per planted cohort, 1 random elsewhere.
    selected = np.zeros(tagged.size, dtype=bool)
    for c in planted_cohorts:
        sl = slice(c * cohort_size, (c + 1) * cohort_size)
        idx = np.arange(c * cohort_size, (c + 1) * cohort_size)
        tag_idx = idx[tagged[sl]]
        untag_idx = idx[~tagged[sl]]
        chosen = np.concatenate(
            [rng.choice(tag_idx, 20, replace=False), rng.choice(untag_idx, 5, replace=False)]
        )
        selected[chosen] = True
    for c in range(n_cohorts):
        if c not in planted_cohorts:
            selected[rng.choice(np.arange(c * cohort_size, (c + 1) * cohort_size))] = True

    results = cohort_enrichment(selected, tagged, cohort_ids)
    combined = combine_cohorts(results)
    cohort_sizes = np.full(n_cohorts, cohort_size)
    tagged_counts = np.array(
        [int(tagged[c * cohort_size : (c + 1) * cohort_size].sum()) for c in range(n_cohorts)]
    )
    placebo = placebo_rate(
        cohort_sizes, tagged_counts, int(selected.sum()), seed=seed + 1
    )
    signal_detected = combined["is_hit"] and \
        set(combined["passing_cohort_ids"]) == set(planted_cohorts)
    return {
        "selection_size": int(selected.sum()),
        "per_cohort": results,
        "combined": combined,
        "placebo": placebo,
        "signal_detected": signal_detected,
        "self_test_passed": bool(signal_detected and placebo["passed"]),
    }


# ===========================================================================
# ЧАСТЬ 2. Ввод/вывод, вердикт, реестр (порт cli.py)
# ===========================================================================
# N3 fix (robustness wave 2): boolean flags are parsed against an explicit
# whitelist; anything else is a clean input error, not a silent False — a
# user writing "2" as a truthy integer must not lose selections silently.
_BOOL_TRUTHY = ("1", "true", "yes", "y", "t")
_BOOL_FALSY = ("0", "false", "no", "n", "f")
# N4: an empty or NaN cell is not an unrecognized value; it is coerced to
# False but counted for an aggregated stderr warning (never silent).
_BOOL_EMPTY = ("", "nan")


def _parse_bool_cell(value, column: str, row_no: int, empties: list) -> bool:
    """Parse one boolean flag cell (TSV column value or JSON field).

    Empty/NaN cell -> False + (row_no, column) appended to `empties` for an
    aggregated warning; unrecognized non-empty value -> clean error (exit 2).
    """
    s = str(value).strip().lower()
    if s in _BOOL_TRUTHY:
        return True
    if s in _BOOL_FALSY:
        return False
    if s in _BOOL_EMPTY:
        empties.append((row_no, column))
        return False
    _fail(f"error: unrecognized boolean value {str(value).strip()!r} in "
          f"column {column!r} (data row {row_no}); allowed values: "
          f"1/0/true/false/yes/no/y/n/t/f; an empty or NaN cell counts as "
          f"False with a warning")


def _warn_input_notes(empties: list, cohorts: list) -> None:
    """N4: aggregated stderr warnings for silently-coerced input cells."""
    if empties:
        detail = ", ".join(f"row {r}: {c}" for r, c in empties[:8])
        more = f" ... (+{len(empties) - 8} more)" if len(empties) > 8 else ""
        print(f"warning: {len(empties)} empty/NaN cell(s) in boolean columns "
              f"treated as False ({detail}{more})", file=sys.stderr)
    n_empty_cohort = sum(1 for c in cohorts if not str(c).strip())
    if n_empty_cohort:
        print(f"warning: {n_empty_cohort} row(s) have an empty cohort label; "
              f"they form a separate cohort '' in the output", file=sys.stderr)


def _check_duplicate_items(items: list) -> None:
    """N5 fix: duplicate item rows double-count in the population (M, K, n,
    k) and silently shift the verdict. Any automatic resolution (keep
    first/last) would be an arbitrary silent edit of the data, so a
    duplicate is a clean input error: the user decides what the file means.
    """
    seen: dict = {}
    for i, it in enumerate(items, 1):
        if it in seen:
            _fail(f"error: duplicate item {it!r}: data row {i} repeats data "
                  f"row {seen[it]}; each row is one item classification, so "
                  f"duplicates double-count in the population - deduplicate "
                  f"the input file")
        seen[it] = i


def _flag_values(name: str, header: list[str], rows: list[list[str]],
                 items: list[str], label: str) -> list[str]:
    """Per-item flag values: a named column, or membership in an id file."""
    if name in header:
        idx = header.index(name)
        return [row[idx] for row in rows]
    p = Path(name)
    if p.exists():
        ids = {line.strip() for line in p.read_text(encoding="utf-8").splitlines()
               if line.strip()}
        missing = [it for it in items if it not in ids]
        if missing:
            _fail(f"error: {label} id file does not contain {len(missing)} "
                  f"input items (e.g. {missing[0]!r})")
        return ["1" if it in ids else "0" for it in items]
    _fail(f"error: {label}={name!r} is neither a column ({header}) "
          f"nor an existing id file")


def load_input(path: str, cohort_col: str, selected_col: str, tagged_col: str):
    """Load input; return (items, selected, tagged, cohort_ids) numpy arrays.

    cohort_ids are remapped to consecutive ints 0..n-1 (enrichment_core
    requires int cohort ids); use cohort_label_map to translate back.
    """
    p = Path(path)
    if not p.exists():
        _fail(f"error: input file not found: {p}")
    try:
        text = p.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        _fail(f"error: input file is not valid UTF-8: {p} "
              f"(re-save it with UTF-8 encoding)")
    # N2 fix: a UTF-8 BOM is an encoding artifact, tolerated exactly like
    # CRLF line endings (stripped transparently, no warning): stripping it
    # cannot change the parse, while keeping it either silently corrupts the
    # first item label or rejects the file with a confusing header message.
    text = text.lstrip("\ufeff")
    if not text.strip():
        _fail(f"error: input file is empty: {p}")
    if p.suffix.lower() == ".json" or text.lstrip().startswith("["):
        try:
            records = json.loads(text)
        except json.JSONDecodeError as e:
            _fail(f"error: input is not valid JSON: {e} (file: {p})")
        if not isinstance(records, list) or not records:
            _fail("error: JSON input must be a non-empty array of record "
                  "objects with keys item, cohort, selected, tagged")
        try:
            items: list = []
            cohorts: list = []
            empties: list = []
            sel_b: list = []
            tag_b: list = []
            for i, r in enumerate(records, 1):
                items.append(str(r["item"]))
                cohorts.append(str(r["cohort"]))
                sel_b.append(_parse_bool_cell(r["selected"], "selected", i, empties))
                tag_b.append(_parse_bool_cell(
                    r.get("tagged", r.get("tag", False)), "tagged", i, empties))
        except KeyError as e:
            _fail(f"error: JSON record is missing required key {e} "
                  f"(required: item, cohort, selected; optional: tagged/tag)")
        except TypeError:
            _fail("error: JSON input must be an array of objects; every "
                  "record needs keys item, cohort, selected, tagged")
        _check_duplicate_items(items)
        _warn_input_notes(empties, cohorts)
        return items, np.array(sel_b, bool), np.array(tag_b, bool), np.array(cohorts)
    delim = "\t" if (p.suffix.lower() in (".tsv", ".txt")
                     or "\t" in text.splitlines()[0]) else ","
    reader = csv.reader(text.splitlines(), delimiter=delim)
    raw = [r for r in reader if r and any(c.strip() for c in r)]
    if len(raw) < 2:
        # N1 fix: a header-only file (0 data rows) is not a failed analysis;
        # a silent FAIL verdict on it would look like an honestly run check.
        _fail(f"error: input has no data rows: {p} (header-only file - "
              f"nothing to analyze; add data rows with item, cohort, "
              f"selected, tagged)")
    header = [h.strip() for h in raw[0]]
    rows = raw[1:]
    item_idx = header.index("item") if "item" in header else 0
    items = [r[item_idx] for r in rows]
    _check_duplicate_items(items)
    cohorts = _flag_values(cohort_col, header, rows, items, "cohorts")
    sel = _flag_values(selected_col, header, rows, items, "selected")
    tag = _flag_values(tagged_col, header, rows, items, "tagged")
    empties: list = []
    sel_b = [_parse_bool_cell(s, "selected", i + 1, empties)
             for i, s in enumerate(sel)]
    tag_b = [_parse_bool_cell(t, "tagged", i + 1, empties)
             for i, t in enumerate(tag)]
    _warn_input_notes(empties, cohorts)
    return (items, np.array(sel_b, bool), np.array(tag_b, bool),
            np.array(cohorts))


def sha256_file_lf(path: Path) -> str:
    """sha256 over LF-normalized content (the project-wide hashing rule).

    Все пины sha256 в этом проекте — по LF-нормализованному содержимому;
    CRLF-чекоут даёт другой хеш сырых байтов (для golden input.tsv:
    FA430B11... по LF, B217F312... по CRLF — измерено при портировании).
    """
    text = path.read_text(encoding="utf-8")
    return hashlib.sha256(text.replace("\r\n", "\n").encode("utf-8")).hexdigest()


def build_verdict(results, combined, placebo, q,
                  cohort_label_map=None) -> dict:
    """cohort_label_map: {int cohort id: original label} for readable output."""
    cmap = cohort_label_map or {}

    def _label(cid):
        return cmap.get(cid, cid)

    per_cohort = [
        {
            "cohort": _label(r.cohort), "M": r.M, "K": r.K, "n": r.n, "k": r.k,
            "EF": round(r.ef, 4), "z": round(r.z, 3), "p": r.p,
            "BH_pass": r.bh_pass, "cohort_pass": r.passes,
        }
        for r in results if r.n > 0 or r.passes
    ]
    passing = [r for r in results if r.passes]
    verdict = "PASS" if combined["is_hit"] and placebo["passed"] else "FAIL"
    return {
        "q_fdr": q,
        "cohort_pass_count": combined["n_passing_cohorts"],
        "cohort_pass_min_required": combined["min_required"],
        "passing_cohort_ids": [_label(c) for c in combined["passing_cohort_ids"]],
        "is_hit": combined["is_hit"],
        "placebo_hits": placebo["hits"],
        "placebo_n": placebo["n_placebo"],
        "placebo_rate": round(placebo["rate"], 4),
        "placebo_max_allowed": placebo["max_allowed"],
        "placebo_pass": placebo["passed"],
        "EF_passing_cohorts": [round(r.ef, 4) for r in passing],
        "z_passing_cohorts": [round(r.z, 3) for r in passing],
        "per_cohort": per_cohort,
        "verdict": verdict,
    }


REGISTRY_TEMPLATE = """# T7 registry record (F-18 skeleton, F-33 patch)
schema_version: {schema_version}
record_id: "{record_id}"
status: "{status}"
created_utc: "{created_utc}"
content_hash: "sha256:{content_hash}"
osf_url: null

protocol:
  domain: "{domain}"
  corpus_snapshot:
    source: "{corpus_source}"
    snapshot_id: "{snapshot_id}"
    dictionary_frozen_at: "{dict_frozen_at}"
  t0: {t0}                      # T0 freeze/birth point (numeric or date, NOT vocab id)
  t0_vocab: "{t0_vocab}"        # frozen vocabulary identifier [T0]
  g_star: "{g_star}"
  measures:                     # placeholder until filled (F-29: m/k/W null)
    mu: null
    k: null
    window: null
  nu_proxy: "{nu_proxy}"
  delta: null                   # effect-size delta - placeholder (waits F-10)
  cohorts: "{cohorts}"
  lag_zone_excluded: true
params:
  k_count_threshold: {k_count_threshold}
  bh_fdr_q: {bh_fdr_q}
  z_min: {z_min}
  min_passing_cohorts: {min_passing_cohorts}
  placebo_n: {placebo_n}
  placebo_max_rate: {placebo_max_rate}
success_criteria: |
{success_criteria}
fail_interpretation: |
{fail_interpretation}

results_ref: "{results_ref}"
decision_ref: null
notes: null
"""


def _yaml_quote(s: str) -> str:
    return str(s).replace('"', '\\"')


def _record_slug(t0: str) -> str:
    return _SLUG_RE.sub("-", t0).strip("-") or "unspecified"


def _content_hash(body: str) -> str:
    """sha256 of the record body minus content_hash line, timestamps, comments."""
    stripped = []
    for ln in body.splitlines():
        if ln.startswith("#") or ln.lstrip().startswith("content_hash:") \
                or ln.lstrip().startswith("created_utc:"):
            continue
        stripped.append(ln)
    payload = "\n".join(stripped).rstrip("\n")
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


def build_record(verdict_block: dict, args, results_ref: str) -> dict:
    """F-18 record fields (pre-registration body) from CLI args."""
    efs = verdict_block["EF_passing_cohorts"] or [0.0]
    zs = verdict_block["z_passing_cohorts"] or [0.0]
    created = getattr(args, "registry_created_utc", None) or \
        _dt.datetime.now(_dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    success = getattr(args, "registry_success_criteria", None) or \
        "enrichment > 1; z >= {z_min} in >= {min_cohorts} cohorts post-t0; " \
        "placebo rate <= {placebo_max_rate}".format(
            z_min=args.z_threshold, min_cohorts=args.min_cohorts,
            placebo_max_rate=PLACEBO_MAX_RATE)
    fail = getattr(args, "registry_fail_interpretation", None) or \
        "no cohort passes (z < {z_min} in >= {min_cohorts} cohorts) or " \
        "placebo rate > {placebo_max_rate}: nu_proxy treated as " \
        "threshold artifact".format(
            z_min=args.z_threshold, min_cohorts=args.min_cohorts,
            placebo_max_rate=PLACEBO_MAX_RATE)
    return {
        "schema_version": 1,
        "record_id": args.registry_record_id,
        "status": args.registry_status,
        "created_utc": created,
        "osf_url": None,
        "domain": args.registry_domain,
        "corpus_source": args.registry_corpus_source,
        "snapshot_id": args.registry_snapshot_id,
        "dict_frozen_at": args.registry_dictionary_frozen_at,
        "t0": args.registry_t0,
        "t0_vocab": args.t0,
        "g_star": args.registry_g_star,
        "nu_proxy": args.registry_nu_proxy,
        "cohorts": args.registry_cohorts_desc,
        "k_count_threshold": args.registry_k_count_threshold,
        "bh_fdr_q": args.q,
        "z_min": args.z_threshold,
        "min_passing_cohorts": args.min_cohorts,
        "placebo_n": args.placebo,
        "placebo_max_rate": PLACEBO_MAX_RATE,
        "success_criteria": success,
        "fail_interpretation": fail,
        "results_ref": results_ref,
        "lag_zone_excluded": True,
        "delta": None,
        # run facts (not part of the F-18 body): for the results artifact
        "run_facts": {
            "verdict": verdict_block["verdict"],
            "run_utc": verdict_block.get("run_utc"),
            "input_file": args.input,
            "selection_size": verdict_block.get("selection_size", "unknown"),
            "placebo_rate": verdict_block["placebo_rate"],
            "passing_cohort_ids": verdict_block["passing_cohort_ids"],
            "min_ef": round(min(efs), 4),
            "max_z": round(max(zs), 3),
        },
    }


def write_registry(path: str, verdict_block: dict, args) -> None:
    rec = build_record(verdict_block, args, results_ref=None)
    results_path = str(path).rsplit(".", 1)[0] + ".results.yaml"
    # YAML-safety: backslashes inside double-quoted scalars are escape
    # characters, so a raw Windows path makes the skeleton unparseable
    # (found in tests 2026-12-16). Paths are emitted posix-style.
    rec["results_ref"] = Path(results_path).as_posix()
    # results artifact: run facts, separate file per F-18 §47-50
    rf = rec.pop("run_facts")
    results_body = (
        "# run-facts artifact (F-33; separate from F-18 record body)\n"
        f"record_ref: \"{rec['record_id']}\"\n"
        f"verdict: \"{rf['verdict']}\"\n"
        f"run_utc: \"{rf['run_utc']}\"\n"
        f"input_file: \"{Path(rf['input_file']).as_posix()}\"\n"
        f"selection_size: {rf['selection_size']}\n"
        f"placebo_rate: {rf['placebo_rate']}\n"
        f"passing_cohort_ids: {rf['passing_cohort_ids']}\n"
        f"min_ef: {rf['min_ef']}\n"
        f"max_z: {rf['max_z']}\n"
    )
    Path(results_path).write_text(results_body, encoding="utf-8")
    body = REGISTRY_TEMPLATE.format(
        schema_version=rec["schema_version"],
        record_id=_yaml_quote(rec["record_id"]),
        status=rec["status"],
        created_utc=rec["created_utc"],
        content_hash="PLACEHOLDER",
        domain=_yaml_quote(rec["domain"]),
        corpus_source=_yaml_quote(rec["corpus_source"]),
        snapshot_id=_yaml_quote(rec["snapshot_id"]),
        dict_frozen_at=_yaml_quote(rec["dict_frozen_at"]),
        t0=rec["t0"],
        t0_vocab=_yaml_quote(rec["t0_vocab"]),
        g_star=_yaml_quote(rec["g_star"]),
        nu_proxy=_yaml_quote(rec["nu_proxy"]),
        cohorts=_yaml_quote(rec["cohorts"]),
        k_count_threshold=rec["k_count_threshold"],
        bh_fdr_q=rec["bh_fdr_q"],
        z_min=rec["z_min"],
        min_passing_cohorts=rec["min_passing_cohorts"],
        placebo_n=rec["placebo_n"],
        placebo_max_rate=rec["placebo_max_rate"],
        success_criteria=_block_text(rec["success_criteria"]),
        fail_interpretation=_block_text(rec["fail_interpretation"]),
        results_ref=rec["results_ref"],
    )
    body = body.replace("sha256:PLACEHOLDER", "sha256:" + _content_hash(body))
    Path(path).write_text(body, encoding="utf-8")
    print(f"run-facts artifact written: {results_path}", file=sys.stderr)


def _block_text(text: str) -> str:
    """Indent a multi-line string for a YAML literal block (|)."""
    if not text.endswith("\n"):
        text += "\n"
    return "".join("  " + ln + "\n" for ln in text.splitlines(True))


# ===========================================================================
# ЧАСТЬ 3. Движок-надстройки порта: отчёт, манифест, golden-selftest
#          (новые функции engine; ядро и вердикт-контракт не менялись)
# ===========================================================================
def _utc_now() -> str:
    return _dt.datetime.now(_dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def execute_run(items, selected, tagged, cohort_ids, args) -> tuple[dict, list, dict]:
    """T2-T6: общий код `run` и selftest.

    Возвращает (verdict_block, results, inv_label_map), где inv_label_map
    переводит внутренние int-идентификаторы когорт обратно в исходные метки.
    """
    labels = sorted(set(map(str, cohort_ids.tolist())))
    label_map = {lab: i for i, lab in enumerate(labels)}
    cohort_ids = np.array([label_map[str(c)] for c in cohort_ids.tolist()])
    inv_label_map = {i: lab for lab, i in label_map.items()}
    results = cohort_enrichment(selected, tagged, cohort_ids,
                                q=args.q, z_threshold=args.z_threshold)
    combined = combine_cohorts(results, min_cohorts=args.min_cohorts)
    # T5 placebo: per-cohort sizes and tagged counts from the actual input
    sizes, tcounts = [], []
    for c in np.unique(cohort_ids):
        in_c = cohort_ids == c
        sizes.append(int(in_c.sum()))
        tcounts.append(int((tagged & in_c).sum()))
    placebo = placebo_rate(np.array(sizes), np.array(tcounts),
                           int(selected.sum()), n_placebo=args.placebo,
                           seed=args.seed, min_cohorts=args.min_cohorts)
    block = build_verdict(results, combined, placebo, q=args.q,
                          cohort_label_map=inv_label_map)
    block["selection_size"] = int(selected.sum())
    block["run_utc"] = _utc_now()
    block["t0_vocab"] = args.t0
    block["date_fixed"] = args.date
    return block, results, inv_label_map


def build_report(block: dict, results: list, inv_label_map: dict,
                 input_path: Path, input_sha: str, args) -> str:
    """Human-readable отчёт прогона (report.md). Честная рамка включена всегда."""
    def _label(cid):
        return inv_label_map.get(cid, cid)

    max_z = max((r.z for r in results), default=0.0)
    passed = [r for r in results if r.passes]
    n_selected = block["selection_size"]
    lines = []
    lines.append("# alien_audit — отчёт прогона обогащения")
    lines.append("")
    lines.append(f"- Инструмент: alien_audit v{ENGINE_VERSION} "
                 f"({PORT_SOURCE})")
    lines.append(f"- run_utc: {block['run_utc']}")
    lines.append(f"- Вход: {input_path.as_posix()}")
    lines.append(f"- SHA-256 входа (LF-нормализация): `{input_sha}`")
    lines.append(f"- t0_vocab: {block['t0_vocab']}; date_fixed: {block['date_fixed']}")
    lines.append(f"- Items: {n_selected} selected из {sum(r.M for r in results)}; "
                 f"когорт: {len(results)}")
    lines.append("")
    lines.append("## Замороженные параметры (одинаковы для всех прогонов этого verdict-контракта)")
    lines.append("")
    lines.append("| параметр | значение |")
    lines.append("|---|---|")
    lines.append(f"| BH-FDR q | {block['q_fdr']} |")
    lines.append(f"| z_min | {args.z_threshold} |")
    lines.append(f"| min_passing_cohorts | {block['cohort_pass_min_required']} |")
    lines.append(f"| placebo_n | {block['placebo_n']} |")
    lines.append(f"| placebo_max_rate | {block['placebo_max_allowed']} |")
    lines.append(f"| seed | {args.seed} |")
    lines.append("")
    lines.append("## Результат по когортам")
    lines.append("")
    lines.append("M — размер когорты; K — tagged в когорте; n — selected в когорте; "
                 "k — selected AND tagged; EF = (k/n)/(K/M); z — z-гейт обогащения "
                 "(nu-прокси); mu_baseline — среднее гипергеометрии n·K/M (случайный "
                 "бейзлайн; это НЕ каноническая mu формулы v3).")
    lines.append("")
    lines.append("| cohort | M | K | n | k | mu_baseline | EF | z | p | BH_pass | cohort_pass |")
    lines.append("|---|---|---|---|---|---|---|---|---|---|---|")
    for r in results:
        mean = r.n * r.K / r.M if r.M else 0.0
        lines.append(
            f"| {_label(r.cohort)} | {r.M} | {r.K} | {r.n} | {r.k} | {mean:.4g} | "
            f"{round(r.ef, 4)} | {round(r.z, 3)} | {r.p:.6g} | "
            f"{r.bh_pass} | {r.passes} |")
    empty = [r for r in results if r.n == 0 and not r.passes]
    if empty:
        lines.append("")
        lines.append(f"Когорты без selected-items ({', '.join(_label(r.cohort) for r in empty)}) "
                     f"не участвуют в вердикте: обогащение на пустой выборке не определяется "
                     f"(контроль пустого enrichment).")
    lines.append("")
    lines.append("## Вердикт")
    lines.append("")
    lines.append(
        f"- **{block['verdict']}** (cohort_pass_count = "
        f"{block['cohort_pass_count']} при минимуме "
        f"{block['cohort_pass_min_required']}; is_hit = {block['is_hit']}; "
        f"placebo = {block['placebo_hits']}/{block['placebo_n']} "
        f"(rate {block['placebo_rate']}, максимум допустимого "
        f"{block['placebo_max_allowed']}) -> placebo_pass = "
        f"{block['placebo_pass']})")
    lines.append("")
    lines.append("## Почему такой вердикт (разбор по критериям)")
    lines.append("")
    reasons = []
    if passed:
        reasons.append(f"прошли когорты: {', '.join(_label(r.cohort) for r in passed)} "
                       f"(EF {', '.join(str(round(r.ef, 4)) for r in passed)}; "
                       f"z {', '.join(str(round(r.z, 3)) for r in passed)})")
    else:
        reasons.append(f"ни одна когорта не прошла все три критерия "
                       f"(BH q={block['q_fdr']}, EF>1, z>={args.z_threshold}); "
                       f"максимальный наблюдённый z = {round(max_z, 3)}")
    if block["cohort_pass_count"] < block["cohort_pass_min_required"]:
        reasons.append(f"прошедших когорт {block['cohort_pass_count']} < "
                       f"минимума {block['cohort_pass_min_required']}")
    if not block["placebo_pass"]:
        reasons.append(f"placebo rate {block['placebo_rate']} > допустимого "
                       f"{block['placebo_max_allowed']} — сигнал не специфичен")
    else:
        reasons.append(f"placebo чистый: {block['placebo_hits']}/{block['placebo_n']} "
                       f"случайных выборок дали бы такой же сигнал")
    for i, rsn in enumerate(reasons, 1):
        lines.append(f"{i}. {rsn}.")
    if block["verdict"] == "PASS":
        lines.append("")
        lines.append("PASS означает: при замороженных порогах сигнал обогащения "
                     "воспроизводится в достаточном числе когорт и не воспроизводится "
                     "на случайных выборках того же размера. Это свойство порогов, "
                     "не предсказание.")
    lines.append("")
    lines.append("## Честная рамка (не удалять)")
    lines.append("")
    lines.append("- Формула v3 («перепредставленность против замороженного chance "
                 "в датированных фиксациях») НЕ валидирована. Инструмент показывает "
                 "методологию и прозрачность, не предсказания.")
    lines.append("- mu/nu: в этом движке реализован только nu-прокси (z-гейт "
                 "обогащения, поле protocol.nu_proxy реестра F-18). Полная пара мер "
                 "mu (co-occurrence) и nu (комплемент-дефицит) формулы v3 здесь не "
                 "вычисляется; mu_baseline в таблице — случайный бейзлайн гипергеометрии.")
    lines.append("- Вердикт PASS/FAIL — свойство порогов (z_min, число когорт, "
                 "placebo rate) при замороженных параметрах; смена порогов меняет "
                 "вердикт.")
    lines.append("- Сегментный вывод допустимо формулировать только мягко: "
                 "«какие сегменты выглядят незанятыми по открытым данным».")
    lines.append("")
    lines.append("## Воспроизводимость")
    lines.append("")
    lines.append("```")
    lines.append(f"python alien_audit.py run --input {input_path.as_posix()} "
                 f"--t0 {args.t0} --date {args.date} --seed {args.seed}")
    lines.append("```")
    lines.append("")
    lines.append("Детерминизм: алгоритмическая часть (z, p, EF, BH, placebo при "
                 "фиксированном seed) воспроизводится байт-в-байт; поле вердикта, "
                 "меняющееся между прогонами, одно — run_utc (санкционированный diff "
                 "golden MANIFEST). Без scipy пер-когортные p отличаются на уровне "
                 "~1e-16 relative (log-gamma fallback).")
    lines.append("")
    return "\n".join(lines)


def build_manifest(block: dict, input_path: Path, input_sha: str,
                   out_files: dict, args) -> dict:
    """manifest.json прогона: параметры + sha256 артефактов (LF-нормализация)."""
    return {
        "tool": "alien_audit",
        "engine_version": ENGINE_VERSION,
        "port_source": PORT_SOURCE,
        "command": "run",
        "run_utc": block["run_utc"],
        "input_file": input_path.as_posix(),
        "input_sha256_lf": input_sha,
        "params": {
            "q_fdr": args.q,
            "z_min": args.z_threshold,
            "min_passing_cohorts": args.min_cohorts,
            "placebo_n": args.placebo,
            "placebo_max_rate": PLACEBO_MAX_RATE,
            "seed": args.seed,
            "t0_vocab": args.t0,
            "date_fixed": args.date,
        },
        "verdict_summary": {
            "verdict": block["verdict"],
            "cohort_pass_count": block["cohort_pass_count"],
            "placebo_hits": block["placebo_hits"],
            "placebo_n": block["placebo_n"],
            "placebo_rate": block["placebo_rate"],
            "selection_size": block["selection_size"],
            "max_z_observed": max(
                (c["z"] for c in block["per_cohort"]), default=None),
        },
        "outputs_sha256_lf": out_files,
        "notes": [
            "sha256 считается по LF-нормализованному содержимому (LF-контракт пакета).",
            "run_utc — поле-штамп времени; между прогонами меняется только оно.",
            "Формула v3 не валидирована; вердикт — свойство зафиксированных порогов.",
        ],
    }


# --------------------------------------------------------------------------
# golden-кейс: глубокое сравнение с эталоном (порт tests/test_golden._deep_equal)
# --------------------------------------------------------------------------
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


def _count_comparisons(got, exp) -> int:
    """Число листьев/узлов, проверяемых глубоким сравнением (для отчёта)."""
    if isinstance(got, dict) and isinstance(exp, dict):
        return sum(_count_comparisons(got[k], exp[k])
                   for k in got if k in exp and k != "run_utc")
    if isinstance(got, list) and isinstance(exp, list):
        return 1 + sum(_count_comparisons(g, e) for g, e in zip(got, exp))
    return 1


def golden_selftest(seed: int = GOLDEN_SEED) -> dict:
    """Прогон golden-кейса + сверка с каноном. Все числа — из артефактов,
    не из воздуха: SHA-пины MANIFEST, поле-в-поле сравнение с expected_verdict."""
    checks: dict[str, object] = {}
    ok = True

    # 1. Пины SHA-256 из golden MANIFEST.md
    input_sha = sha256_file_lf(GOLDEN_INPUT)
    checks["input_sha256_lf"] = input_sha
    checks["input_sha256_match"] = input_sha.upper() == GOLDEN_INPUT_SHA256
    ok &= checks["input_sha256_match"]

    raw = GOLDEN_EXPECTED.read_bytes()
    expected_sha = hashlib.sha256(raw).hexdigest().upper()
    checks["expected_artifact_sha256"] = expected_sha
    checks["expected_artifact_sha256_match"] = expected_sha == GOLDEN_EXPECTED_SHA256
    ok &= checks["expected_artifact_sha256_match"]
    # эталон хранится в UTF-16 LE с BOM (находка f33 sec.1)
    expected = json.loads(raw.decode("utf-16"))

    # 2. Структура входа: 60 строк данных (61 строка файла с заголовком)
    n_lines = len(GOLDEN_INPUT.read_text(encoding="utf-8")
                  .replace("\r\n", "\n").rstrip("\n").splitlines())
    checks["input_file_lines"] = n_lines
    checks["input_data_rows"] = n_lines - 1
    checks["input_data_rows_match"] = (n_lines - 1) == GOLDEN_DATA_ROWS
    ok &= checks["input_data_rows_match"]

    # 3. Прогон движка на golden-входе (те же флаги, что в MANIFEST)
    _A = types.SimpleNamespace(
        input=str(GOLDEN_INPUT),
        cohorts=DEFAULT_COHORT_COL, selected=DEFAULT_SELECTED_COL,
        tagged=DEFAULT_TAGGED_COL,
        q=Q_FDR, z_threshold=Z_THRESHOLD, min_cohorts=MIN_COHORTS,
        placebo=N_PLACEBO, seed=seed,
        t0=GOLDEN_ARGS_T0, date=GOLDEN_ARGS_DATE,
        registry_out=None,
    )

    items, selected, tagged, cohort_ids = load_input(
        _A.input, _A.cohorts, _A.selected, _A.tagged)
    block, results, _inv = execute_run(items, selected, tagged, cohort_ids, _A)
    block["run_utc"] = _utc_now()  # фиксируем фактическое время прогона

    # 4. Канон-числа (F-021): verdict FAIL, z=2.615, EF=1.6, placebo 0/200
    zs = {c["cohort"]: c["z"] for c in block["per_cohort"]}
    efs = {c["cohort"]: c["EF"] for c in block["per_cohort"]}
    ps = {c["cohort"]: c["p"] for c in block["per_cohort"]}
    checks["verdict"] = block["verdict"]
    checks["verdict_match"] = block["verdict"] == "FAIL"
    ok &= checks["verdict_match"]
    checks["z_cohort_A"] = zs.get("A")
    checks["z_cohort_B"] = zs.get("B")
    checks["z_match"] = zs.get("A") == GOLDEN_Z and zs.get("B") == GOLDEN_Z
    ok &= checks["z_match"]
    checks["EF_cohort_A"] = efs.get("A")
    checks["EF_match"] = efs.get("A") == GOLDEN_EF and efs.get("B") == GOLDEN_EF
    ok &= checks["EF_match"]
    checks["p_cohort_A"] = ps.get("A")
    checks["placebo_hits"] = block["placebo_hits"]
    checks["placebo_n"] = block["placebo_n"]
    checks["placebo_match"] = (block["placebo_hits"], block["placebo_n"]) == GOLDEN_PLACEBO
    ok &= checks["placebo_match"]
    checks["placebo_pass"] = block["placebo_pass"]
    checks["cohort_pass_count"] = block["cohort_pass_count"]
    # mu_baseline (случайный бейзлайн гипергеометрии; НЕ каноническая mu v3)
    checks["mu_baseline_cohort_A"] = hypergeom_baseline(8, 20, 10, 10)[0]

    # 5. Поле-в-поле сравнение с эталоном (run_utc — санкционированный diff)
    diffs = _deep_equal(block, expected, "verdict")
    checks["verdict_fields_compared"] = _count_comparisons(block, expected)
    checks["verdict_diffs"] = diffs
    checks["verdict_fields_match"] = not diffs
    ok &= checks["verdict_fields_match"]

    # 6. Planted-signal self-test ядра (F-017: детектирует засаженные когорты,
    #    placebo <= 5%; на каноническом seed — 0/200)
    core = self_test(seed=seed)
    checks["core_self_test_passed"] = core["self_test_passed"]
    checks["core_signal_detected"] = core["signal_detected"]
    checks["core_placebo_hits"] = core["placebo"]["hits"]
    checks["core_placebo_n"] = core["placebo"]["n_placebo"]
    checks["core_scipy_available"] = HAVE_SCIPY
    ok &= core["self_test_passed"]

    checks["selftest_passed"] = bool(ok)
    checks["run_utc"] = block["run_utc"]
    return checks


def cmd_selftest(args) -> int:
    checks = golden_selftest(seed=args.seed)
    print(json.dumps(checks, indent=2, ensure_ascii=False, default=str))
    # человекочитаемая сводка в stderr — чтобы число было видно сразу
    print(
        f"golden: verdict={checks['verdict']} z(A)={checks['z_cohort_A']} "
        f"z(B)={checks['z_cohort_B']} EF={checks['EF_cohort_A']} "
        f"placebo={checks['placebo_hits']}/{checks['placebo_n']} "
        f"input_sha={str(checks['input_sha256_lf'])[:8].upper()}... "
        f"expected_sha={str(checks['expected_artifact_sha256'])[:8].upper()}... "
        f"fields_match={checks['verdict_fields_match']} "
        f"core_placebo={checks['core_placebo_hits']}/{checks['core_placebo_n']}",
        file=sys.stderr)
    return 0 if checks["selftest_passed"] else 1


def cmd_run(args) -> int:
    if args.placebo < 1:
        _fail(f"error: --placebo must be a positive integer (got "
              f"{args.placebo}); at least one random resample is required "
              f"for a placebo rate")
    items, selected, tagged, cohort_ids = load_input(
        args.input, args.cohorts, args.selected, args.tagged)
    block, results, inv_label_map = execute_run(items, selected, tagged,
                                                cohort_ids, args)
    input_path = Path(args.input)
    input_sha = sha256_file_lf(input_path)

    out_files: dict[str, str] = {}
    if args.out_dir:
        out_dir = Path(args.out_dir)
        out_dir.mkdir(parents=True, exist_ok=True)
        verdict_json = json.dumps(block, indent=2, ensure_ascii=False)
        (out_dir / "verdict.json").write_text(verdict_json + "\n",
                                              encoding="utf-8", newline="\n")
        report = build_report(block, results, inv_label_map, input_path,
                              input_sha, args)
        (out_dir / "report.md").write_text(report, encoding="utf-8", newline="\n")
        out_files["verdict.json"] = sha256_file_lf(out_dir / "verdict.json")
        out_files["report.md"] = sha256_file_lf(out_dir / "report.md")
        manifest = build_manifest(block, input_path, input_sha, out_files, args)
        (out_dir / "manifest.json").write_text(
            json.dumps(manifest, indent=2, ensure_ascii=False) + "\n",
            encoding="utf-8", newline="\n")
        print(f"report written: {(out_dir / 'report.md').as_posix()}", file=sys.stderr)
        print(f"manifest written: {(out_dir / 'manifest.json').as_posix()}",
              file=sys.stderr)

    print(json.dumps(block, indent=2, ensure_ascii=False))
    if args.registry_out:
        # F-33 sec.4 residual: protocol.t0 (claim freeze/birth point) is a
        # different concept from --date (T1 run date). It must come from the
        # data-freeze step explicitly; defaulting it to --date was a semantic
        # bug (a silent default in an immutable record is dishonest).
        if args.registry_t0 is None:
            _fail(
                "error: --registry-out requires --registry-t0 (protocol.t0: "
                "the freeze/birth point of the claim, year or date). --date "
                "is the T1 run date and is NOT reused as t0 (f33 sec.4)")
        if args.registry_record_id is None:
            year = _dt.datetime.now(_dt.timezone.utc).year
            args.registry_record_id = \
                f"RR-{year}-{_record_slug(str(args.registry_t0))}"
        if args.registry_dictionary_frozen_at is None:
            args.registry_dictionary_frozen_at = args.date
            print("warning: --registry-dictionary-frozen-at defaulted to "
                  "--date (the run date); the real dictionary freeze date "
                  "must be fixed BEFORE the run - set it explicitly "
                  "(f33 sec.4 semantics)", file=sys.stderr)
        if args.registry_k_count_threshold is None:
            if args.registry_domain == "ngram":
                args.registry_k_count_threshold = NGRAM_K_COUNT_THRESHOLD
                print(f"info: params.k_count_threshold defaulted to "
                      f"{NGRAM_K_COUNT_THRESHOLD} (F-28 fix; see cli.py "
                      f"comment)", file=sys.stderr)
            else:
                _fail(
                    "error: --registry-out with domain != ngram requires an "
                    "explicit --registry-k-count-threshold: a 0 placeholder "
                    "must never be written into an immutable F-18 record "
                    "(f33 sec.4 residual)")
        write_registry(args.registry_out, block, args)
        print(f"registry record written: {args.registry_out}", file=sys.stderr)
    return 0 if block["verdict"] == "PASS" else 1


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(
        prog="alien_audit",
        description="Аудит обогащения: гипергеометрия + BH-FDR + когортный "
                    "блокинг + placebo. Порт движка исследовательского форка "
                    "(golden/nu/v1). "
                    "Формула v3 не валидирована — методология, не предсказания.")
    ap.add_argument("--version", action="version",
                    version="alien_audit " + __version__)
    sub = ap.add_subparsers(dest="cmd", required=True)

    run = sub.add_parser("run", help="T2-T6: load input, enrich, block, placebo, verdict")
    run.add_argument("--input", required=True, help="input TSV/CSV/JSON file")
    run.add_argument("--cohorts", default=DEFAULT_COHORT_COL,
                     help=f"cohort column name or id-file (default {DEFAULT_COHORT_COL})")
    run.add_argument("--selected", default=DEFAULT_SELECTED_COL,
                     help=f"selected-set column name or id-file (default {DEFAULT_SELECTED_COL})")
    run.add_argument("--tagged", default=DEFAULT_TAGGED_COL,
                     help=f"tag-flag column name or id-file (default {DEFAULT_TAGGED_COL})")
    run.add_argument("--q", type=float, default=Q_FDR, help="BH-FDR level (default 0.05)")
    run.add_argument("--z-threshold", type=float, default=Z_THRESHOLD)
    run.add_argument("--min-cohorts", type=int, default=MIN_COHORTS)
    run.add_argument("--placebo", type=int, default=N_PLACEBO,
                     help="placebo N (default 200)")
    run.add_argument("--seed", type=int, default=0)
    run.add_argument("--out-dir", default=None,
                     help="каталог для report.md + verdict.json + manifest.json")
    run.add_argument("--registry-out", default=None,
                     help="write T7 registry-record skeleton YAML (F-18)")
    run.add_argument("--t0", default="unspecified",
                     help="T0 frozen vocabulary ID (t0_vocab; legacy flag "
                          "kept for golden/nu/v1 compatibility - NOT "
                          "protocol.t0, use --registry-t0 for that)")
    run.add_argument("--date", default=_dt.date.today().isoformat(),
                     help="T1 fixation/run date (distinct from protocol.t0)")
    # F-18 registry-record fields (F-33 patch)
    run.add_argument("--registry-record-id", default=None,
                     help="F-18 record_id (default RR-<year>-<t0-slug>)")
    run.add_argument("--registry-status", default="pre_registered",
                     choices=["pre_registered", "post_hoc", "withdrawn"],
                     help="F-18 status")
    run.add_argument("--registry-created-utc", default=None,
                     help="F-18 created_utc (default: now, UTC)")
    run.add_argument("--registry-domain", default="ngram",
                     help="F-18 protocol.domain")
    run.add_argument("--registry-corpus-source", default="unspecified",
                     help="F-18 protocol.corpus_snapshot.source")
    run.add_argument("--registry-snapshot-id", default="unspecified",
                     help="F-18 protocol.corpus_snapshot.snapshot_id")
    run.add_argument("--registry-dictionary-frozen-at", default=None,
                     help="F-18 protocol.corpus_snapshot.dictionary_frozen_at "
                          "(default: --date)")
    run.add_argument("--registry-g-star", default="unspecified",
                     help="F-18 protocol.g_star")
    run.add_argument("--registry-nu-proxy", default="unspecified",
                     help="F-18 protocol.nu_proxy")
    run.add_argument("--registry-cohorts-desc", default="unspecified",
                     help="F-18 protocol.cohorts description")
    run.add_argument("--registry-k-count-threshold", type=int, default=None,
                     help="F-18 params.k_count_threshold (required for "
                          "domain != ngram; ngram default 10 per F-28)")
    run.add_argument("--registry-t0", default=None,
                     help="F-18 protocol.t0: freeze/birth point of the "
                          "claim (number or date), REQUIRED when "
                          "--registry-out is used; distinct from --date "
                          "and from --t0 (f33 sec.4)")
    run.add_argument("--registry-success-criteria", default=None,
                     help="F-18 success_criteria text")
    run.add_argument("--registry-fail-interpretation", default=None,
                     help="F-18 fail_interpretation text")
    run.set_defaults(func=cmd_run)

    st = sub.add_parser("selftest",
                        help="golden-кейс (FAIL, z=2.615, placebo 0/200, "
                             "SHA-пины FA430B11/53CED888) + self-test ядра")
    st.add_argument("--seed", type=int, default=GOLDEN_SEED)
    st.set_defaults(func=cmd_selftest)

    args = ap.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
