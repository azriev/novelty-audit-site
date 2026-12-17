# QUICKSTART — 60 секунд до воспроизводимых цифр

Требования: Python 3.12+ и numpy. Всё. Интернет не нужен, платных API нет,
никаких путей вне этой папки скрипт не читает.

## Одна команда

```
python alien_audit.py selftest
```

Время прогона: ~1.5 с (замерено на этой машине, Python 3.15.2, numpy 2.5.5,
scipy 1.18.1; без scipy чуть дольше из-за log-gamma fallback — не подтверждено
точным замером, порядок тот же).

Реальный вывод прогона 2026-12-17 (stdout, JSON; stderr-сводка ниже):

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
  "run_utc": "2026-12-17T00:12:48Z"
}
```

stderr-сводка того же прогона:

```
golden: verdict=FAIL z(A)=2.615 z(B)=2.615 EF=1.6 placebo=0/200 input_sha=FA430B11... expected_sha=53CED888... fields_match=True core_placebo=0/200
```

Exit code: `0`. Если любое число не совпало с каноном — exit code `1` и
`selftest_passed: false`. Поле `run_utc` — штамп времени, меняется от прогона
к прогону (санкционированный diff в канон-MANIFEST).

## Что проверяет selftest (и откуда взяты канон-числа)

1. `input_sha256_lf` — SHA-256 входа golden-кейса по LF-нормализованному
   содержимому; пин из канон-манифеста golden/nu/v1: `FA430B11...` [Ф].
2. `expected_artifact_sha256` — SHA-256 байтов эталон-артефакта
   (`sample_data/golden_expected_verdict.json`, UTF-16 LE с BOM): `53CED888...` [Ф].
3. Прогон движка на том же входе с теми же замороженными флагами
   (`--t0 vocab-synth-2026-12-16 --date 2026-12-16 --seed 20260301`) →
   `verdict FAIL`, `z=2.615` в когортах A и B, `EF=1.6`, `placebo 0/200`,
   `cohort_pass_count=0` [Ф — воспроизводится у вас за прогон].
4. Поле-в-поле сравнение вердикта движка с эталоном: совпадают все поля,
   кроме `run_utc` (37 узлов сравнения в методике этого скрипта; канон-факт
   F-019 формулирует это как 21/21 полей — методика подсчёта другая, суть
   одна: полное совпадение).
5. `core_*` — self-test статистического ядра: в синтетическую популяцию
   (50 когорт × 100 items) засажен сигнал в 3 когортах; ядро обязано найти
   именно их и дать чистый placebo (здесь 0/200) [Ф F-017].

## Что означают цифры

| число | смысл |
|---|---|
| `z=2.615` | z-гейт обогащения: насколько со-встречаемость k=8 превышает случайный бейзлайн (среднее 5.0, std ≈1.147) при тех же маргиналах когорты |
| `EF=1.6` | enrichment factor = (k/n)/(K/M) = (8/10)/(10/20); >1 значит «чаще, чем случайно» |
| `p=0.011507…` | односторонняя p гипергеометрии P(X≥k) — шанс увидеть k≥8 при случайном размещении |
| `placebo 0/200` | ни одна из 200 случайных выборок того же размера не дала бы такого сигнала при тех же порогах |
| `verdict FAIL` | консервативный протокол: z=2.615 < z_min=3.0 → 0 когорт прошло при минимуме 2. FAIL — свойство порогов, а не «доказательство отсутствия» |
| `mu_baseline=5.0` | среднее гипергеометрии n·K/M — случайный бейзлайн со-встречаемости. Это НЕ каноническая mu формулы v3 (см. «Границы») |

Файлы golden-кейса — дословные копии канона `research/alien-forks/golden/nu/v1/`
(см. `sample_data/golden_MANIFEST.md`).

## Прогон на своём датасете того же формата

```
python alien_audit.py run --input путь\к\файлу.tsv --t0 vocab-synth-2026-12-16 --date 2026-12-16 --seed 20260301 --out-dir out
```

- вход: TSV/CSV/JSON с колонками `item, cohort, selected, tagged`
  (имена колонок настраиваются флагами `--cohorts/--selected/--tagged`);
- полная спецификация входа — форматы (TSV/CSV/JSON), кодировка UTF-8,
  допустимые значения флагов, поведение на ошибках — в
  [INPUT_FORMAT.md](INPUT_FORMAT.md);
- «id file»/«id-файл» в сообщениях об ошибках — текстовый файл со списком
  item'ов (по одному id в строке), передаваемый флагу
  `--cohorts/--selected/--tagged` вместо имени колонки: если id-файл содержит
  все item'ы входа, соответствующий флаг считается равным 1 у каждого item'а
  (режим «флаг по списку»; выбрать подмножество строк id-файлом нельзя) —
  подробности в INPUT_FORMAT.md, §3;
- stdout — вердикт JSON; в `out/` появятся `report.md` (человекочитаемый
  отчёт с честной рамкой), `verdict.json` и `manifest.json` (параметры +
  SHA-256 артефактов);
- exit code: `0` = PASS, `1` = FAIL. Для golden-входа вердикт FAIL и exit 1 —
  это ожидаемый канон, не ошибка.

## Второй датасет (OpenAlex)

Реальный датасет из OpenAlex API: 100 работ по теме T10247 (Perovskite
Materials and Applications), когорты 2010–2017, `selected` = `is_oa`,
`tagged` = подтема T10607. Сборка и проверки — см.
`../research/alien-monetize/dataset_openalex/README.md` (сырые ответы API
сохранены в `sample_data/openalex_raw_*.json`).

```
python alien_audit.py run --input sample_data/openalex_sample_100.tsv --t0 openalex-topics-2026-12-17 --date 2026-12-17 --seed 20261217 --out-dir ../research/alien-monetize/dataset_openalex/run_out
```

Реальный stdout прогона 2026-12-17 (две служебные строки + вердикт JSON,
совпадающий с `verdict.json`; run_utc меняется от прогона к прогону):

```
report written: ../research/alien-monetize/dataset_openalex/run_out/report.md
manifest written: ../research/alien-monetize/dataset_openalex/run_out/manifest.json
{
  "q_fdr": 0.05,
  "cohort_pass_count": 0,
  "cohort_pass_min_required": 2,
  "passing_cohort_ids": [],
  "is_hit": false,
  "placebo_hits": 0,
  "placebo_n": 200,
  "placebo_rate": 0.0,
  "placebo_max_allowed": 0.05,
  "placebo_pass": true,
  "EF_passing_cohorts": [],
  "z_passing_cohorts": [],
  "per_cohort": [
    {"cohort": "2013", "M": 3, "K": 0, "n": 1, "k": 0, "EF": 0.0, "z": 0.0, "p": 1.0, "BH_pass": false, "cohort_pass": false},
    {"cohort": "2015", "M": 20, "K": 5, "n": 7, "k": 1, "EF": 0.5714, "z": -0.791, "p": 0.9169891640866873, "BH_pass": false, "cohort_pass": false},
    {"cohort": "2016", "M": 30, "K": 1, "n": 4, "k": 0, "EF": 0.0, "z": -0.392, "p": 1.0, "BH_pass": false, "cohort_pass": false},
    {"cohort": "2017", "M": 42, "K": 5, "n": 16, "k": 2, "EF": 1.05, "z": 0.092, "p": 0.6414817531633963, "BH_pass": false, "cohort_pass": false}
  ],
  "verdict": "FAIL",
  "selection_size": 28,
  "run_utc": "2026-12-17T00:24:50Z",
  "t0_vocab": "openalex-topics-2026-12-17",
  "date_fixed": "2026-12-17"
}
```

Exit code: `1` (FAIL). Ожидаемый исход: порог z_min=3.0 при такой мощности
выборки (k≤2 пересечений на когорту) статистически недостижим, а глобальный
EF популяции ≈1.02 заметного обогащения и не предполагает [Ф — вердикт;
интерпретация — см. README датасета]. SHA-256 входа (LF):
`7F7DE08F972816C4292F5378DD72FC8C4BFB22931BEFEFC7824A8ABEBF7B4AEA`.

## Границы (прочитать до использования)

- Формула v3 «перепредставленность против замороженного chance в датированных
  фиксациях» НЕ валидирована. Этот инструмент — методология и прозрачность
  (замороженные параметры, SHA-манифест, placebo), не предсказатель [Ф, CANON].
- В этом движке реализован только nu-прокси (z-гейт обогащения). Полная пара
  мер mu/nu формулы v3 не вычисляется; `mu_baseline` — случайный бейзлайн
  гипергеометрии [Ф — по коду].
- Второй датасет есть: `sample_data/openalex_sample_100.tsv` (100 реальных
  работ OpenAlex, раздел «Второй датасет (OpenAlex)» выше) — прогон 2026-12-17
  дал вердикт FAIL [Ф]. Датированных USPTO-строк в формате (item, cohort,
  selected, tagged) в доступных данных корпуса по-прежнему нет (ru_data —
  исследовательские markdown-документы, не датасеты); внешний бэктест на
  USPTO остаётся отдельной миссией [Ф — по состоянию корпуса].
- Вердикт валиден только при тех же замороженных порогах (z_min=3.0,
  ≥2 когорты, BH q=0.05, placebo 200, rate ≤5%); смена порогов меняет вердикт.
- Переносимость на другие ОС/версии numpy — не подтверждено; детерминизм
  placebo опирается на стабильность `numpy.random.default_rng` (PCG64).

## Тесты (опционально, ~14 с)

```
python -m unittest discover -s tests
```

Ожидаемый итог: `Ran 72 tests ... OK` [Ф — прогон 2026-12-17].

Маркировка: [Ф] — проверено прогоном/файлом корпуса; «не подтверждено» — не
проверено (помечено в тексте).

STATUS: DONE
