# TROUBLESHOOTING — alien_audit CLI

A symptom → cause → fix reference for the command-line tool. Every error message
below is **verbatim output of a real run** of this CLI. The failure list comes
from a 25-case misbehavior matrix (empty and header-only files, wrong encodings,
wrong columns and separators, broken JSON, bad flag values, duplicates, hostile
spreadsheet cells, and more), re-verified by spot runs on 2026-12-17
(Python 3.15.2, Windows). If your copy prints Python tracebacks with internal
file paths on these inputs, it is older than this documentation — update the
package.

## 1. Exit codes: how to tell an error from a result

| exit | stdout | stderr | meaning |
|---|---|---|---|
| `0` | verdict JSON | — | the run completed and the verdict is **PASS** (or `selftest` matched all reference numbers) |
| `1` | verdict JSON | possibly `warning:` lines | the run completed and the verdict is **FAIL**. This is a result, not a crash |
| `2` | empty | one line `error: …` (or an argparse usage block) | the run **did not happen**: the input file or a flag was rejected. There is no verdict — fix the input |

Quick check: if stdout contains a JSON object with `"verdict": …`, the analysis
ran; exit 1 just means FAIL. If stderr is a single `error: …` line and stdout is
empty, nothing was analyzed.

## 2. The file will not load (exit 2)

| Symptom (stderr, verbatim) | Cause | Fix |
|---|---|---|
| `error: input file not found: <path>` | the path does not exist — a typo, or the file is in another folder | check the path; run from the engine folder or pass an absolute path |
| `error: input file is empty: <path>` | the file is 0 bytes (or contains only whitespace) | the export probably failed; re-save the file with data |
| `error: input file is not valid UTF-8: <path> (re-save it with UTF-8 encoding)` | the bytes are not UTF-8 — typically the file was saved in a legacy encoding (Windows-1251, UTF-16) | re-save the file with UTF-8 encoding |
| `error: input has no data rows: <path> (header-only file - nothing to analyze; add data rows with item, cohort, selected, tagged)` | the file has only the header row, 0 data rows | add data rows; a header alone is not an analyzable dataset |
| `error: input is not valid JSON: Expecting property name enclosed in double quotes: line 1 column 32 (char 31) (file: <path>)` | the `.json` file is truncated or corrupted; the parser message names the exact break position | check the file's integrity; re-export the JSON and retry |
| `error: JSON record is missing required key 'selected' (required: item, cohort, selected; optional: tagged/tag)` | a JSON record lacks a required key (`item`, `cohort` or `selected`); a sibling message `error: JSON input must be a non-empty array of record objects…` means the top level is not a non-empty array of objects | add the missing key to every record; `tagged` is optional (alias `tag`); the format is an array of objects — see INPUT_FORMAT.md |

## 3. Columns, separator, values (exit 2)

| Symptom (stderr, verbatim) | Cause | Fix |
|---|---|---|
| `error: selected='selected' is neither a column (['item', 'cohort', 'sel', 'tag']) nor an existing id file` | a required column is missing or renamed (the list in parentheses shows the columns actually found); the same applies to `cohort` and `tagged` | rename the column, or map it with `--selected` / `--cohorts` / `--tagged`. "…nor an existing id file" means the value was also not found as an id file; note that an id file must list **all** input items — selecting a subset of rows via an id file is not possible (use a column instead) |
| `error: cohorts='cohort' is neither a column (['item,cohort,selected,tagged']) nor an existing id file` | the file uses commas but has a `.tsv` extension: the extension forces tab separation, so the whole header was read as one column | save with real tabs, or rename the file to `.csv` (the separator is then detected automatically), or export a genuine comma-separated CSV |
| `error: unrecognized boolean value '-1' in column 'selected' (data row 1); allowed values: 1/0/true/false/yes/no/y/n/t/f; an empty or NaN cell counts as False with a warning` | a flag cell holds a value outside the allowed list (here `-1`; the same check covers `2`, `1.5`, `да`, and other non-standard values) | normalize flags to `1/0` (or any pair from the allowed list); empty and NaN cells are tolerated as False with a warning |
| `error: duplicate item 'a1': data row 10 repeats data row 1; each row is one item classification, so duplicates double-count in the population - deduplicate the input file` | the same item id appears in more than one data row; duplicates would double-count in the statistics | deduplicate the input so each item appears once |

## 4. Command-line flags (exit 2)

| Symptom (stderr, verbatim) | Cause | Fix |
|---|---|---|
| `error: --placebo must be a positive integer (got 0); at least one random resample is required for a placebo rate` | `--placebo 0` (the same message with `got -5` for negative values): the placebo rate needs at least one random resample | pass a positive integer; the documented default is `--placebo 200` |
| `alien_audit run: error: the following arguments are required: --input` (preceded by a usage block) — or, with no subcommand at all: `alien_audit: error: the following arguments are required: cmd` | a required argument is missing: `run` was called without `--input`, or the CLI was called without `run`/`selftest` | add `--input FILE`; a call looks like `python alien_audit.py run --input file.tsv --t0 … --date … --seed …` |

## 5. The run completed, but the result looks wrong

| Symptom | Cause | Fix |
|---|---|---|
| stderr shows `warning: 3 empty/NaN cell(s) in boolean columns treated as False (row 1: selected, row 2: selected, row 2: tagged)` and/or `warning: 1 row(s) have an empty cohort label; they form a separate cohort '' in the output`; the run continues and prints a verdict | empty or NaN boolean cells are counted as False; rows with an empty cohort label form their own unnamed cohort | if unintended, clean the input; the warnings name the exact rows affected |
| verdict FAIL with `cohort_pass_count: 0` while the file has only one cohort | the method requires at least 2 passing cohorts; with one cohort the verdict is FAIL by construction. This is an honest result, not a malfunction | add a second cohort, or treat the dataset as insufficient for the procedure |
| exit code 1 and you are unsure whether the tool crashed | no: on a valid input, exit 1 means the verdict is FAIL (exit 0 only for PASS) | read the verdict JSON on stdout; a FAIL reflects the frozen thresholds, not a defect |

## 6. Quiet behaviors that are not errors

- **Extra columns are silently ignored.** Columns beyond `item`, `cohort`,
  `selected`, `tagged` (however named) do not affect the statistics at all.
- **A UTF-8 BOM is not stripped.** If `item` is the first column, the first
  item name may carry an invisible `\ufeff` prefix (displays as `ï»¿a1` in some
  editors) while the statistics stay unchanged; if `cohort` is the first
  column, the file may be rejected with a confusing column-list message.
  Safest: save input as UTF-8 **without BOM**.
- **CRLF line endings are fine** (normalized on read).
- **Spreadsheet-formula cells are inert.** Values like `=cmd|' /c calc'!`,
  `+2+2`, `@SUM(1,2)` are treated as literal item names; the engine contains no
  code-execution paths. When opening the verdict/report in Excel or similar,
  apply your usual CSV-injection hygiene.
- **Huge or negative cohort labels are preserved verbatim** as strings in the
  verdict (e.g. `9999999999999999999999999999999`); check your `--cohorts`
  mapping if numeric labels were not intended.

## 7. Input format in one paragraph

TSV (extension `.tsv`/`.txt`, tab-separated), CSV (any other extension: tab if
present in the first line, otherwise comma), or JSON (an array of objects).
Encoding: UTF-8. Columns: `item` (id), `cohort` (group label), `selected`
(flag), `tagged` (flag); names are remappable via `--cohorts/--selected/--tagged`.
Allowed flag values: `1/0/true/false/yes/no/y/n/t/f`. A meaningful run needs at
least 2 cohorts; fewer yield a FAIL verdict by construction. Full specification
with examples: **[INPUT_FORMAT.md](INPUT_FORMAT.md)**; a one-command start and
the selftest semantics: **[QUICKSTART.md](QUICKSTART.md)**.

## 8. Honest limits of this document

- It covers the CLI layer and input parsing only. The statistical core is not
  discussed here (see README) and was not changed by any fix described above;
  the bundled test suite (`python -m unittest discover -s tests`) covers it.
- Not tested: multi-million-row files; CSV quoting variants (quote characters
  inside fields); behavior on non-Windows operating systems and without scipy
  on malformed inputs. No hangs were observed on any of the 25 cases (all under
  3 seconds, 60-second timeout never triggered).
- All messages were captured from real runs on 2026-12-17. No guarantee of
  compatibility with future versions — verify against `--help` and
  INPUT_FORMAT.md in your own copy.
- `selftest` exits 0 when every reference number matches; if a number deviates,
  the output contains `selftest_passed: false` (details in QUICKSTART).
- A PASS verdict is valid only at the same frozen thresholds (z_min=3.0, at
  least 2 cohorts, BH q=0.05, placebo 200, rate ≤5%); changing thresholds
  changes the verdict. The underlying scoring formula is **not validated**:
  PASS/FAIL is a property of the procedure, not a claim about the market or a
  proof of absence.
- This file references only files shipped in this package; it contains no
  external links or contacts.
