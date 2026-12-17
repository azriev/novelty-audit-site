# sample_data — golden-кейс ν (golden/nu/v1), дословная копия

Все три файла ниже — дословные копии канон-артефактов
`research/alien-forks/golden/nu/v1/` (F-29; FACTS.md F-021):

| файл здесь | канон-источник | SHA-256 |
|---|---|---|
| `golden_input.tsv` | `golden/nu/v1/input.tsv` | `FA430B11BBC7E088EF67D74A8BE82F52A7939E4329A46EF6BBAF9A001B3A05A7` (LF-нормализация) |
| `golden_expected_verdict.json` | `golden/nu/v1/expected_verdict.json` | `53CED8886D88EECD85603FB18D0C9F0A639E025E42A61E7C526D797FDD2409EC` (байты файла, UTF-16 LE с BOM) |
| `golden_MANIFEST.md` | `golden/nu/v1/MANIFEST.md` | этот файл — копия канона + раздел «Адаптация порта» в конце |

Второго датасета из корпуса здесь нет и не выдумано: датированных
USPTO-строк в формате (item, cohort, selected, tagged) в `ru_data/` и
мастер-реестрах нет (ru_data — исследовательские markdown-документы, не
датасеты). Это честно помечено в QUICKSTART.md.

---

# golden/nu/v1 — golden-кейс ν (F-29)

## Назначение
Первый golden-кейс для валидации ν-реализаций по формату F-18 §2: эталонируется
**поведение** (данный вход → данный выход), не код. Формат v1 упрощён относительно
эталонного плана F-18 (input.jsonl / expected.json / CASES.yaml / GOLDEN.md) —
это первый fixture от CLI F-21, не полный bank-формат; см. f29-registry-validation.md.

## Замороженный вход
- `input.tsv` — копия `tooling/test_input_f21.tsv` (61 строка: header + 60 items;
  когорты A,B — по 20 items, K=10, n=10, k=8 → EF=1.6, z=2.615; когорта C —
  только tagged, без selected, контроль пустого enrichment).
- SHA-256: `FA430B11BBC7E088EF67D74A8BE82F52A7939E4329A46EF6BBAF9A001B3A05A7`

## Ожидаемый выход
- `expected_verdict.json` — verdict JSON от `cli.py run` (T2–T6), зафиксирован
  2026-12-15 UTC. Вердикт **FAIL** (консервативный протокол: z=2.615 < z_min=3.0
  → cohort_pass_count=0 < min_required=2; placebo 0/200 → placebo_pass=true).
- SHA-256: `53CED8886D88EECD85603FB18D0C9F0A639E025E42A61E7C526D797FDD2409EC`
- Дифф-допуск при воспроизведении: все поля идентичны, КРОМЕ `run_utc`
  (текущая отметка времени прогона — детерминированность алгоритмической части
  подтверждена: два подряд прогона отличаются только этим полем).

## Команда воспроизведения
```
python cli.py run --input input.tsv --t0 vocab-synth-2026-12-16 --date 2026-12-16 --seed 20260301
```
exit code = 1 (FAIL). Строгое соответствие: критерии verdict'а из F-18 params
(z_min=3.0, bh_fdr_q=0.05, min_passing_cohorts=2, placebo_n=200,
placebo_max_rate=0.05) — совпадают с дефолтами CLI.

## Пиннинг реализаций
- `tooling/cli.py` @ commit a9017c9 (258 строк)
  SHA-256: `B2B8B40CE40FA7145EE8AFE069BE1B296DC4F0F2B96E83E8882973451DF627AC`
- Совместимость: golden/nu/v1 ↔ cli.py на момент коммита a9017c9.

## Правила версионирования [F-18 §2]
- Каталог `golden/nu/vN/` иммутабелен после публикации; правка = новая версия vN+1.
- Реализация заявляет совместимость с конкретным vN.

---

## Адаптация порта (engine/, 2026-12-17 — этот раздел НЕ часть канона)

- Движок портирован в `engine/alien_audit.py` как самодостаточный CLI;
  ядро (гипергеометрия, BH-FDR, когортный блокинг, placebo) и вердикт-контракт
  перенесены без изменения семантики. Указанный выше пин `cli.py @ a9017c9`
  относится к ИСХОДНОМУ коду в `research/alien-forks/tooling/`, не к порту.
- Команда воспроизведения для порта:
  `python alien_audit.py run --input sample_data/golden_input.tsv --t0 vocab-synth-2026-12-16 --date 2026-12-16 --seed 20260301`
  (exit code 1 = FAIL, как в каноне) или короче:
  `python alien_audit.py selftest`.
- Воспроизведение портом сверено 2026-12-17: verdict FAIL, z=2.615 (A и B),
  EF=1.6, p=0.011507068782610578 (scipy 1.18.1), placebo 0/200, поле-в-поле
  совпадение с `golden_expected_verdict.json` кроме `run_utc`.
- Статус валидации формулы v3: НЕ валидирована (перманентная рамка CANON).

STATUS: DONE
