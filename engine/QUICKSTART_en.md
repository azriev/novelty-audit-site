# QUICKSTART (EN) — reproducible numbers in 60 seconds

Requirements: Python 3.12+ and numpy. That is all. No internet needed, no paid
APIs, the script reads nothing outside this folder. License: MIT (file `LICENSE`).

## One command

```
python alien_audit.py selftest
```

Runtime: ~1.5 s (measured: Python 3.15.2, numpy 2.5.5, scipy 1.18.1; without
scipy it is a bit slower due to the log-gamma fallback — not confirmed by an
exact measurement, same order of magnitude).

Actual output of the run of 2026-12-17 (stdout, JSON; stderr summary below):

```json
{
  "input_sha256_lf": "fa430b11bbc7e088ef67d74a8be82f52a7939e4329a46ef6bbaf9a001b3a05a7",
  "input_sha256_match": true,
  "expected_artifact_sha256": "53CED8886D88EECD85603FB18D0C9F0A639E025E42A61E7C526D797FDD2409EC",
  "expected_artifact_sha256_match": true,
  "input_file_lines": 61,
  "input_data_rows": 60,
  "input_data_rows_match": true,
  "verdict": "FAIL",
  "verdict_match": true,
  "z_cohort_A": 2.615,
  "z_cohort_B": 2.615,
  "z_match": true,
  "EF_cohort_A": 1.6,
  "EF_match": true,
  "p_cohort_A": 0.011507068782610578,
  "placebo_hits": 0,
  "placebo_n": 200,
  "placebo_match": true,
  "placebo_pass": true,
  "cohort_pass_count": 0,
  "mu_baseline_cohort_A": 5.0,
  "verdict_fields_compared": 37,
  "verdict_diffs": [],
  "verdict_fields_match": true,
  "core_self_test_passed": true,
  "core_signal_detected": true,
  "core_placebo_hits": 0,
  "core_placebo_n": 200,
  "core_scipy_available": true,
  "selftest_passed": true,
  "run_utc": "2026-12-17T00:26:16Z"
}
```

stderr summary of the same run:

```
golden: verdict=FAIL z(A)=2.615 z(B)=2.615 EF=1.6 placebo=0/200 input_sha=FA430B11... expected_sha=53CED888... fields_match=True core_placebo=0/200
```

Exit code: `0`. If any number deviates from the canon — exit code `1` and
`selftest_passed: false`. The `run_utc` field is a timestamp; it is the only
field that changes between runs (the sanctioned diff of the golden MANIFEST).

## What selftest checks (and where the canonical numbers come from)

1. `input_sha256_lf` — SHA-256 of the golden-case input over LF-normalized
   content; the pin comes from the golden-case manifest (golden/nu/v1):
   `FA430B11...` [F].
2. `expected_artifact_sha256` — SHA-256 of the bytes of the expected-verdict
   artifact (`sample_data/golden_expected_verdict.json`, UTF-16 LE with BOM):
   `53CED888...` [F].
3. Running the engine on the same input with the same frozen flags
   (`--t0 vocab-synth-2026-12-16 --date 2026-12-16 --seed 20260301`) →
   verdict `FAIL`, `z=2.615` in cohorts A and B, `EF=1.6`, `placebo 0/200`,
   `cohort_pass_count=0` [F — reproduced on your machine in one run].
4. Field-by-field comparison of the engine verdict with the expected artifact:
   all fields match except `run_utc` (37 compared nodes by this script's
   counting method; the canon fact F-019 states the same as 21/21 fields —
   different counting method, same substance: a complete match).
5. `core_*` — self-test of the statistical core: a signal is planted into 3
   cohorts of a synthetic population (50 cohorts × 100 items); the core must
   find exactly those cohorts and produce a clean placebo (here 0/200) [F —
   fact F-017].

## What the numbers mean

| number | meaning |
|---|---|
| `z=2.615` | enrichment z-gate: how much the co-occurrence k=8 exceeds the random baseline (mean 5.0, std ≈1.147) at the same cohort marginals |
| `EF=1.6` | enrichment factor = (k/n)/(K/M) = (8/10)/(10/20); >1 means "more often than random" |
| `p=0.011507…` | one-sided hypergeometric p-value P(X≥k) — the chance of seeing k≥8 under random placement |
| `placebo 0/200` | none of 200 random selections of the same size would produce such a signal at the same thresholds |
| `verdict FAIL` | conservative protocol: z=2.615 < z_min=3.0 → 0 cohorts passed out of a minimum of 2. FAIL is a property of the thresholds, not "proof of absence" |
| `mu_baseline=5.0` | hypergeometric mean n·K/M — the random co-occurrence baseline. This is NOT the canonical mu of formula v3 (see "Limits") |

The golden-case files are the golden/nu/v1 canon; the manifest is reproduced
verbatim in `sample_data/golden_MANIFEST.md`.

## Running on your own dataset of the same format

```
python alien_audit.py run --input path/to/file.tsv --t0 vocab-synth-2026-12-16 --date 2026-12-16 --seed 20260301 --out-dir out
```

- input: TSV/CSV/JSON with the columns `item, cohort, selected, tagged`
  (column names are configurable via `--cohorts/--selected/--tagged`);
  the full input specification — formats, flag values, edge cases, error
  behavior — is in [INPUT_FORMAT.md](INPUT_FORMAT.md);
- an "id file" in error messages is a text file listing item ids (one per
  line) that can be passed to `--cohorts/--selected/--tagged` instead of a
  column name; if the id file contains all input items, the corresponding
  flag counts as 1 for every item (list-based membership; selecting a subset
  of rows via an id file is not possible) — see INPUT_FORMAT.md, §3;
- stdout is the verdict JSON; `out/` will contain `report.md` (a human-readable
  report with the honesty frame built in), `verdict.json` and `manifest.json`
  (parameters + SHA-256 of the artifacts);
- exit code: `0` = PASS, `1` = FAIL. For the golden input the verdict FAIL and
  exit 1 are the expected canon, not an error.

## Limits (read before use)

- Formula v3 ("over-representation against a frozen chance in dated
  fixations") is NOT validated. This tool is about methodology and
  transparency (frozen parameters, SHA manifest, placebo) — not a predictor
  [F].
- The underlying formula (v3) is NOT validated as a predictor: the run gives
  you a transparent, reproducible picture of your data, not a forecast
  [F — wording kept verbatim from the project's public honesty blocks].
- What this is NOT: not a prediction, not peer review, not legal advice, not a
  guarantee of novelty [F — verbatim from the public honesty block].
- The machine output (verdict.json) is never presented as a "verdict of
  scarcity/deficit" — it is a run status against frozen thresholds. The
  engine's output maps which segments look unoccupied in open data as of the
  snapshot date; it never issues a "verdict of deficit" [F — verbatim wording
  from the public honesty block].
- Only the nu-proxy (the enrichment z-gate) is implemented in this engine. The
  full pair of measures mu/nu of formula v3 is not computed; `mu_baseline` is
  the hypergeometric random baseline [F — by code].
- There is no second dataset in `sample_data/`: no dated USPTO rows in the
  (item, cohort, selected, tagged) format were found in the data available at
  porting time. Only the golden input (60 data rows) exists — therefore an
  external backtest on real data has not been run yet (a separate task)
  [F — as of the state of this package].
- The verdict is valid only at the same frozen thresholds (z_min=3.0, ≥2
  cohorts, BH q=0.05, placebo 200, rate ≤5%); changing thresholds changes the
  verdict.
- No personal data, no internal documents, no closed databases [F — verbatim
  from the public honesty block; the input uses de-identified labels only].
- Portability to other OS/numpy versions — not confirmed; placebo determinism
  relies on the stability of `numpy.random.default_rng` (PCG64).
- Public availability of the engine as a repository — not confirmed until the
  repo is published [F — as of the state of this package].

## Tests (optional)

```
python -m unittest discover -s tests
```

Expected result: `Ran 72 tests ... OK` [F — run 2026-12-17]. Older copies of
this folder (before the input-robustness suites were added) reported 28 or 49 tests.

Marking: [F] — verified by a run or by a file of the package; [S] — judgment;
[G] — hypothesis; "not confirmed" — not verified (marked in the text).

STATUS: DONE
