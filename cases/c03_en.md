# Case C03 — "Sustainable polymers": novelty audit of a research direction

Package: "Research-direction audit" (`auditproduct/`). File: `cases/c03.md` (RU source) → EN twin `site_en_pack2/en_pages2/c03_en.md`. Case date: 2026-12-17. EN wave 2.

> **CASE DISCLAIMER (mandatory).** Demonstration case: the client, sources, all numbers, hashes and dates are **synthetic** ([S-demo]/[V]). Format of a deliverable, not the result of a real order. The product has zero real paid cases [S, r4]. Any resemblance to real directions is coincidental.

Label legend: [F] = confirmed in-project, [S] = judgement, [G] = hypothesis/assumption, [V] = fictional training fact, [S-demo] = synthetic demonstration number.

---

## Layer 1. First variant of the audit (base run)

### 1.1 Client brief [V]

```
Order: AUD-2026-026 (demo)
Client: R&D group of a packaging-film producer (anonymous, 11 people)
Profile: V (engineering team before an internal investment)
Format: full audit $119 [G internal price list №7; RU twin 9 900 ₽]; 50% prepayment [F internal price list §3]
Order date: 2026-11-05; start: 2026-11-07
```

- **Client's verbatim request:** "The board asks: biodegradable films for frozen foods — has everyone already tried everything, or is there room to move? We don't need hype, we need an analysis."
- **Working formulation (agreed):** "Compositions and technologies of biodegradable polymer films for low-temperature applications: over-representation of component combinations against a frozen chance baseline in patent publications and open publications post-t₀."
- **Client decision:** an internal investment into the direction (annual R&D budget).
- **Dated stream:** open feed of patent publications PolyReg [V] (filing dates 2012–2026) + preprint server ChemPrint [V] (2014–2026).
- **Red flags:** the client insisted on "comparison with competitors by market shares" — outside the subject (the audit is not market intelligence); agreed to remove it from the scope, the marketing part handed to their consultant [S].
- Gates G1.1–G1.4: **GO** [S-demo].

### 1.2 Atom map (dictionary)

Units = components: polymer base × plasticizer × barrier layer × forming technology × decomposition environment. Dictionary from fixations dated ≤ t₀: **227 units**, min_count=10, max_ngram=3, sha256 `5c88…d217` [S-demo]. t₀ = 2021 (F2; rationale — the peak of single-use-plastic regulatory bans; scan 2019–2022).

Top-10 atoms pre-t₀:

| # | Atom | pre-t₀ frequency | Agents | Class |
|---|---|---|---|---|
| 1 | PLA base | 71 | 23 | μ-high |
| 2 | PHA composite | 55 | 18 | μ-high |
| 3 | starch blend | 44 | 15 | μ-high |
| 4 | oxygen barrier | 37 | 12 | μ-high |
| 5 | multilayer extrusion | 31 | 10 | μ-high |
| 6 | cold flexibility | 26 | 9 | ν-candidate |
| 7 | industrial compost | 24 | 8 | ν-candidate |
| 8 | marine-environment degradation | 17 | 6 | ν-candidate |
| 9 | anti-fog | 14 | 5 | ν-candidate |
| 10 | nano-cellulose | 12 | 4 | ν-candidate |

K2 guard: rank correlation μ/ν = 0.29 → OK [S-demo].

### 1.3 Frozen baseline (RR summary) [V; mechanics F]

```yaml
RR-id: RR-2026-polymer-01
status: pre_registered
t0: 2021 (F2); t0-scan: grid 2019–2022, published
lag_zone: [2021-H2, 2022-H1] — excluded
dictionary: 227 units; sha256 5c88…d217
measures: {mu: co-occurrence, nu: complement-deficit}
params: {m: 3, k: 3, W: 1y, z_screen: 2.5, z_confirm: 3.0, bh_q: 0.05, max_a: 10}
cohorts: PolyReg × year; ChemPrint × year; adjacent half-years merged
n_min_hard: 10; n_min_work: 30
placebo: {n: 200, criterion: <= 5%}
baseline_pop: snapshot of 92 agents at t₀; sha256 88ab…e531
nu_status: applicable
tooling: cli.py PASS; golden/nu/v1 MATCH [F f15/f21/f33]
```

Cohorts [S-demo]: patents×2022 (n=64), patents×2023 (n=58), ChemPrint×2022–2023 (merged, n=27), patents×2024 (n=49).

### 1.4 Measurement: top anomalous pairs

Screen z≥2.5 → 7 candidates [S-demo]:

```
K1. "marine-environment degradation" × "cold flexibility"   obs=12 exp=3.4  z=3.6  cohorts: patents 2022, 2023
K2. "anti-fog" × "PHA composite"                           obs=10 exp=2.9  z=3.4  cohort: patents 2022
K3. "nano-cellulose" × "oxygen barrier"                    obs=14 exp=4.6  z=3.2  cohort: patents 2023
K4. "marine environment" × "anti-fog"                      obs=7  exp=2.2  z=2.9  cohort: patents 2023
K5. "cold flexibility" × "multilayer extrusion"            obs=9  exp=3.1  z=2.8  cohort: ChemPrint
K6. "industrial compost" × "PLA base"                      obs=22 exp=8.4  z=3.3  cohort: patents 2022
K7. "nano-cellulose" × "marine environment"                obs=6  exp=5.1  z=0.6  cohort: ChemPrint
```

After z=3.0 + BH q=0.05:

| # | Pair | Cohort | Obs | Exp | Enrich | z | BH | Verdict |
|---|---|---|---|---|---|---|---|---|
| K1a | marine×cold | patents×2022 | 12 | 3.4 | 3.5× | 3.6 | fail (BH at 7 candidates) | not confirmed |
| K1b | marine×cold | patents×2023 | 10 | 2.9 | 3.4× | 3.3 | fail | not confirmed |
| K6 | compost×PLA | patents×2022 | 22 | 8.4 | 2.6× | 3.3 | ok | **over-represented** |
| K2, K3, K4, K5 | — | — | — | — | — | 2.8–3.4 | fail | not confirmed |
| K7 | cellulose×marine | ChemPrint | 6 | 5.1 | 1.2× | 0.6 | — | refuted |

The ≥2-cohorts criterion [F a10-ngram] fails for every pair: K1 passed z in both cohorts but failed BH after the correction for 7 candidates; K6 passed BH in only one cohort.

### 1.5 Three artifact checks

1. **Placebo:** 200 pairs → 2 hits (1.0%) ≤ 5% [S-demo] — the test is valid.
2. **Permutation control:** p_perm(K1a)=0.008, p_perm(K1b)=0.014 — z and permutations agree, but BH with multiple candidates is stricter: the result is "borderline", not "confirmed" [S-demo].
3. **Flags:** drift = 11% (<20%) — none; bearer: max single-agent share 14% — none; K2 post-t₀ = 0.31 — OK. The only honest conclusion is "nothing confirmed", and that is not a tool failure but a property of the field on this sample [F disclaimer 5].

### 1.6 Verdict [S-demo; frame F]

**"NOT FOUND" — a symmetric result.** In the testable pairs of post-t₀ fixations, over-representation against the frozen chance baseline is not confirmed: no combination passed z≥3.0, BH q=0.05 and ≥2 cohorts simultaneously. The single BH-passing pair (K6 "compost × PLA") is conservative, over-heated before t₀, and confirmed in only one cohort — marked in the report as "uninteresting by definition" [S].

For the client this meant: the "everyone has tried everything" talk is not supported by the data, but neither is a "free field" supported. The field is described as a density distribution, with no champions. The investment decision is the client's; the audit gives neither a "green light" nor a prohibition [F №16].

### 1.7 What the client received [S-demo]

- A 12-page report: a density map over 227 units, the full table of 7 candidates with "why they failed" bars, an explanation of the BH correction in human language.
- A list of 3 "holes" with the mandatory "why the hole may be an artifact" block (§1.4 skeleton P09): the small ChemPrint sample, the patent indexing lag, closed industrial compositions.
- Appendices: RR.yaml, dictionary, t0_scan, manifest, commands, baseline_snapshot.
- Upsell white-space 19 900 ₽ [G; EN twin ≈ $249 [G]] — the client took a pause "until the next data release" [V].

---

## Layer 2. Extension pass — data detail

### 2.1 Full dictionary map [S-demo]

| Class | Units | Share | Examples |
|---|---|---|---|
| polymer bases | 54 | 24% | PLA, PHA, PBS, starch blends |
| additives / plasticizers | 49 | 22% | glycerol esters, citrate plasticizers |
| barrier layers | 41 | 18% | oxygen barrier, moisture barrier |
| forming technologies | 38 | 17% | multilayer extrusion, casting, blow molding |
| decomposition environments | 27 | 12% | compost, marine environment, soil |
| other | 18 | 8% | labeling, test protocols |

Coverage 86% — G4.4 GO. Stop-list: 15 universals ({polymer, biodegradable, film, layer…}).

### 2.2 Cohorts [S-demo]

| Cohort | Cells | n | Status |
|---|---|---|---|
| patents×2022 | 4→1 | 64 | OK |
| patents×2023 | 4→1 | 58 | OK |
| patents×2024 | 4→1 | 49 | OK |
| ChemPrint×2022–2023 (merged) | 8→2 | 27 | OK, limited power |
| ChemPrint×2024 | 4→1 | **9** | **< n_min_hard → closed** |

ChemPrint is a young channel (since 2014), and preprints are scarce in this niche: chemists publish in journals, and the journal index in the open feed comes with a lag — deliberately not included [S].

### 2.3 Why K1 "collapsed" on BH [S-demo]

- Before the correction: z=3.6 and 3.3 in two cohorts — "beautiful".
- After BH (7 candidates, q=0.05): the adjusted threshold is equivalent to z≈3.5 in both cohorts; K1a passed by a hair (3.6), K1b did not (3.3). The ≥2-cohorts criterion failed.
- The report explains this as a **property of multiple testing**, not "statistics cheating": with 7 hypotheses some will always be at the boundary [S].
- Had the client run only K1 (without the others) — it would have been "confirmed". That is the demonstration of why pre-registering the limit and the list matters: it forbids picking a beautiful pair post-hoc [F a7-counter].

### 2.4 K6 dynamics by year [S-demo]

| Period | obs | exp | enrich |
|---|---|---|---|
| 2022 | 22 | 8.4 | 2.6× |
| 2023 | 17 | 6.9 | 2.5× |
| 2024 | 15 | 6.1 | 2.5× |

K6 — an "over-heated" descriptor: the pair was frequent before t₀; in the report it is used as a density background, not as news [S].

### 2.5 Applicant disambiguation [S-demo]

- Agents = PolyReg applicants (corporate ids) + ChemPrint authors. Corporate families (parent/subsidiary) merged via the open ownership registry [V]; 3 families merged, population 95 → 92.
- The server-side disambiguation refresh frequency — not confirmed [F f20-analog].

---

## Layer 3. Extension pass — error and artifact analysis

### 3.1 What could have gone wrong [S]

1. **The temptation to "sell" K1.** The main temptation of the case: show the client a "confirmed" pair since they are paying. The patch — the ≥2-cohorts criterion + BH, fixed before the reveal [F a10-ngram]. The case is built so that the honest answer sells worse than the flattering one — and that is its main demonstrational value [S].
2. **The journal index of chemistry.** Half of the field's publications sit in closed / lag-indexed journals — open feeds see only part of the field. Disclosed as a limitation (not "there is nothing in the data", but "nothing is over-represented in the open data") [S].
3. **Patent synonyms:** "biodegradable"/"compostable"/"bio-based" — three different regulatory meanings; merging by exact lemma does not conflate them, and the dictionary distinguishes them — checked manually on the top-20 [S].
4. **Filing seasonality:** large players file in batches before reporting dates; yearly cohort blocks smooth this, half-year merging does not. Noted.
5. **Client "insights" without data:** the client asked "just tell us what to do". The audit delivers a map, not a strategy; the strategy is their decision with their risks [F №16].
6. **Analyst error:** in the first draft K7 was computed with a min_count=8 dictionary — the error was caught by the QA cross-check (dictionary sha256 vs run), recomputed; the incident is documented in commands.txt [S-demo].

### 3.2 Red team of the case [F a7-counter; application S]

| Attack | Applicability | Patch |
|---|---|---|
| t₀-scan fitting | t₀=2019 would give a larger post-t₀ window | the scan is published; at t₀=2019 K1 is confirmed in only 1 cohort — the verdict does not change [S-demo] |
| Attack №5 | new applicants 2022+ | snapshot of 92 agents; drift 11% [F patch] |
| Choosing g* to fit the result | 7 candidates out of 24 possible | limit max_a=10, selection by z_screen before confirmation — fixed in the RR [F] |
| "Sell us the beautiful pair" | commercial pressure | refusal; disclaimers 1–6 [F §1.5 skeleton] |

### 3.3 "Not confirmed" items of the case [S-demo]

| # | Statement | Status |
|---|---|---|
| 1 | Completeness of PolyReg across jurisdictions | not confirmed |
| 2 | Journal lag of the ChemPrint niche | not confirmed numerically |
| 3 | Closed industrial compositions | invisible by the frame |
| 4 | Technical feasibility of the "holes" | outside the subject (not a content expertise) [F README §6] |
| 5 | Dynamics after 2024 | outside the vintage |

---

## Layer 4. Extension pass — the "what if" variant [S-demo, counterfactual]

### 4.1 What-if A: the client ordered express (4 900 ₽ [G] in the RU twin; ≈ $59 [G])

Express without the full baseline would give top pairs by raw frequency: K6 and K3 would lead. The client would leave with the conclusion "compostable PLA is mainstream" — true as a descriptor and useless as novelty [S]. The full audit protected against a false direction choice: express here is not "cheaper and the same" but "cheaper and different" [S].

### 4.2 What-if B: a dictionary without decomposition environments (minus 27 units)

The pairs K1, K4, K7 disappear from the dictionary. The remaining 5 candidates give at most z=3.2 without BH. The verdict does not change ("not found"), but the hole map gets poorer: the decomposition environment is exactly the axis on which the client has a product. Lesson: build the dictionary around the client's decision axes, not around assembly convenience [S].

### 4.3 What-if C: t₀ = 2019

Dictionary 198 units; observation window 3 years (2022–2024 after the lag zone). K1: z=3.1 in patents 2023 only. K6: confirmed in 2 cohorts — but it was already "over-heated". Net: at an earlier t₀ the verdict shifts to "occupied by a conservative core", which does not change the client's decision [S-demo]. All three t₀ scenarios are in t0_scan.csv, published.

### 4.4 What would have changed in communication

With "not found", the letter leans on disclaimer 5 and brief question 16: the client had to expect such an outcome from the moment of signing [S ch01 §1.5]. In the demo acceptance dialogue the client asked: "so we paid for 'nothing'?" — the answer: "you paid for checking hypotheses that are not confirmed — that is half the price of the question" [V].

---

## Layer 5. How to show the case to a buyer [S]

### 5.1 Resonance points

- Corporate R&D: "we did not sell you the illusion of a free field — here is what happens when the data cannot support a conclusion".
- Investment committees: a report with an honest "not confirmed" is cheaper than a year of R&D in a field nobody could verify [S].
- Patent bureaus: the case demonstrates BH discipline — a level that distinguishes it from marketing "white-space scans".

### 5.2 What must not be said

- "We proved the field is empty" — not allowed: what is shown is the absence of over-representation in testable pairs of open fixations as of the vintage date [F №16].
- "An empty cell = free money" — Fleming 2001: atypicality lowers average utility [F a5-tech].
- "Guarantee / the only / 100%" — forbidden [F internal legal framework §3].

### Appendix: case mini-FAQ

1. **"Why is this useful if nothing was found?"** Because before the audit the board had "it feels like everything is taken" — now there is a density map and a fixed vintage date [S].
2. **"Why wasn't K1 confirmed if z=3.6?"** BH at 7 hypotheses; the ≥2-cohorts criterion; borderline values are not confirmation [S-demo].
3. **"Do you get many such 'empty' results?"** In the demo portfolio 2 of 12; for real runs one could expect 30–50% [G — not confirmed by sales].
4. **"What about competitors' closed data?"** Invisible by the frame; that is a limitation, not secrecy [F internal legal framework §3].
5. **"What about eco-certifications?"** Outside the subject: the audit does not assess compliance with standards [S].

---

## Appendix A. Full T-card of qualification [V]

```
T1 Dated stream: YES; PolyReg (patent publications with filing dates,
   2012–2026) + ChemPrint (preprints 2014–2026); open [V]
T2 Dictionary: extractable; units = base × additive × barrier × forming ×
   environment; 227 units [V]
T3 Agents: PolyReg applicants (corporate ids, family merging via the open
   ownership registry) + ChemPrint authors [V]
T4 Population: ~171 post-t₀ fixations, 92 agents; cohorts 27–64 [V]
T5 Chance: hypergeometric over cohort blocks + permutation control [V]
T6 Regime: R-type by tempo (mature field, dense stream, 3-year window) [G-estimate]
T7 Flags: the chemistry journal index lags — part of the field is invisible;
   patent families duplicate — merged before the freeze [S]
Qualification verdict: AUDIT POSSIBLE (full) [V]
```

## Appendix B. Economics of hours (internal accounting, [S-demo])

| Stage | Hours | Comment |
|---|---|---|
| Interview + brief | 2.5 | moving the marketing part out of scope |
| Qualification | 2.5 | |
| Freeze + RR | 3.0 | |
| Dictionary | 7.5 | manual analysis of "biodegradable/compostable/bio-based" |
| Baseline + family merging | 5.5 | 3 families merged before the reveal |
| Run + screen | 3.0 | |
| Checks + BH analysis | 4.5 | explaining BH to the client — a separate report page |
| Report | 8.0 | |
| QA | 3.0 | the min_count error in K7 caught (recomputed) |
| Total | 39.5 | timeline 7 working days — the top of the 5–7-day reference range [F] |

## Appendix C. Vintage and manifest [V]

```
manifest.json:
  source: polyreg-export-20261103.csv     sha256 7d31…0f8a
  source: chemprint-dump-20261103.tar.gz  sha256 1b90…e5c4
  snapshot_id: SNAP-8915
  vintage_date: 2026-11-03
  dictionary_sha256: 5c88…d217
  baseline_snapshot_sha256: 88ab…e531
  commands.txt: python 3.11.7, cli.py 1.4.2, seed=20261103
```

## Appendix D. Chapter-8 QA checklist [S-demo]

- [x] Summary ↔ body ↔ appendices cross-checked
- [x] Disclaimers 1–6 verbatim
- [x] Forbidden formulations: grep clean
- [x] The min_count error in K7 documented in commands.txt and fixed BEFORE sending
- [x] The 6 failing candidates are in the table with numbers
- [x] The BH mechanics explained in human language (p. 7)
- [x] "Not confirmed" — 5 items
- [x] No personal data

## Appendix E. Revision journal

**Revision 1 — the skeptical buyer's eyes [S]:**
1. An investment-committee buyer would first ask "and what should I do?" — an explicit page "the audit delivers a map, the decision is yours" was added with a reference to project reference №16, so the "strategy" expectation is defused by text, not by argument.
2. The BH collapse of K1 looked like "an auditor's error" — a human explanation of multiple testing was added, plus the counterexample "if only K1 had been tested".
3. Removed the epithet "over-heated market" from the summary — no temperature was measured, only frequencies.

**Revision 2 — the honesty editor's eyes [S]:**
1. All numbers labeled [S-demo]; 2 places with unlabeled obs/exp fixed.
2. The word "only/единственный" occurs in descriptive contexts only (the only BH-passing pair) — not as marketing superiority; kept.
3. Cross-check with Fleming 2001 [F a5-tech]: no "empty cell = profit" promises in the body.
4. Disclaimer 5 (symmetry) is present both in the verdict and in the acceptance letter.

## Appendix F. Acceptance mini-dialogue [V]

> **Client:** We paid for "nothing found"?
> **Auditor:** You paid for testing over-representation hypotheses — and received the answer "no pair confirmed" with full numbers and thresholds. That is a result, pre-registered as an equal outcome before the run.
> **Client:** And if the field comes alive in a year?
> **Auditor:** Then a new vintage, a new freeze, a new run. This report will remain an honest fixation of the state as of the date.

## Appendix G. Case glossary [S]

- **BH correction** — control of false discoveries under multiple hypotheses (q=0.05) [F].
- **Over-heated pair** — a combination frequent already before t₀; background, not news.
- **Patent family** — filings of one technology in different jurisdictions; merged into one agent-fact.
- **Survivorship in a closed cohort** — the channel sees only surviving players; a second reason for closure.

## Appendix H. What this case does NOT prove [S]

1. That the field is "empty" — the test did not measure deficit.
2. That closed industrial compositions do not exist — they are invisible by the frame.
3. The technical feasibility of any "holes".
4. The investment attractiveness of the direction.
5. Legal cleanliness of any solutions — see attorneys [F].

## Appendix I. Dictionary stop-list and synonym policy [S-demo]

Stop-list (15 universals): polymer, biodegradable, film, layer, material, composition, resin, plastic, sustainable, eco, green, packaging, sheet, blend, granulate.

Synonym policy:
1. "Biodegradable"/"compostable"/"bio-based" — three different units: the regulatory meanings differ; merging is forbidden by the decision journal.
2. Abbreviations (PLA, PHA, PBS) — by exact ticker; spell-outs merge with the abbreviation only on co-occurrence in one title.
3. Russian-language and English-language PolyReg fixations — separate units; no cross-language merging was performed (not confirmed).

Granularity: a component cut into 6 classes; the "decomposition environment" is deliberately kept as an axis — without it the map is useless to the client (see what-if B) [S].

## Appendix J. Cross-check with the project reference

| project reference file | What the case took from it |
|---|---|
| NOTES.md (a10-ngram) | success criterion: enrichment>1, z≥3.0, ≥2 cohorts |
| NOTES.md (a7-nmin) | n_min_hard=10, work 30–50, refusal to lower |
| internal reference §1.4 | the "holes" formulation + artifact block |
| internal reference §1.5 | disclaimers 1–6 |
| internal rule №16 | "we do not issue a deficit verdict" |
| internal price list §1 | refund for a failed report (not needed) |
| auditproduct/methodology ch07 | BH mechanics and its explanation to the client |

## Appendix K. Typical objections to this case [S]

1. **"z=3.6 in two cohorts — and not confirmed? Absurd."** — Not absurd: BH at 7 hypotheses + the strict two-cohort criterion; the report walks through it line by line. Otherwise the method sells the most beautiful pairs, not the most robust ones.
2. **"Then give us at least K1 as 'preliminarily confirmed'."** — No: the grading "confirmed / not confirmed / undetermined" is binary at the gate; intermediate statuses are a way to deceive yourself [S].
3. **"Chemists publish differently — your method doesn't fit them."** — Partially true: the journal lag is a limitation; the conclusion is limited to open fixations, and that is written.
4. **"Make a 'soft' version of the report for the board."** — A one-pager was made, but without removing the limitations: the short version cannot claim more than the full one [S].
5. **"Why don't you recommend the direction?"** — Because a recommendation = taking the risk for the client; the audit delivers a map [F №16].

## Appendix L. Portability checklist for a real order [S]

- [ ] Fix the client's decision BEFORE the start (what they will do with the map)
- [ ] Prepare the BH explanation in advance — "not confirmed" reads as failure
- [ ] Merge patent families before the freeze, with a journal
- [ ] Keep market/marketing questions out of the subject
- [ ] Prepare the board one-pager in parallel with the main report

## Appendix M. Order chronology [S-demo]

| Date | Event |
|---|---|
| 2026-11-05 | inbound request; the marketing part moved out of scope |
| 2026-11-06 | interview; agreement on the subject; 50% prepayment |
| 2026-11-09 | PolyReg + ChemPrint vintage; SNAP-8915 |
| 2026-11-09–10 | t₀-scan 2019–2022; RR-2026-polymer-01 |
| 2026-11-10–12 | dictionary of 227 units; the "biodegradable/compostable/bio-based" analysis |
| 2026-11-12 | baseline: 92 agents; 3 families merged; cohorts |
| 2026-11-13 | run: 7 candidates |
| 2026-11-16 | checks: BH collapses K1; placebo 2/200; permutations |
| 2026-11-17 | min_count incident in K7: caught by QA, recomputed |
| 2026-11-18–20 | 12-page report + the BH explanation |
| 2026-11-20 | QA; revisions; sent |
| 2026-11-27 | acceptance call: "we paid for 'nothing'?" — debrief [V] |
| 2026-12-01 | 50% post-payment; the upsell postponed by the client [V] |

## Appendix N. Deliverable package contents [S-demo]

```
deliverable_RR-2026-polymer-01/
  report.pdf                 12 pages (incl. the "BH in human language" page) ✓
  summary_board.pdf          1 page for the board of directors               ✓
  RR.yaml                    content_hash 2b9d…80f3                          ✓
  dictionary.csv + .sha256   227 units                                       ✓
  t0_scan.csv                grid 2019–2022                                  ✓
  baseline_snapshot.csv      92 agents                                       ✓
  incident_log.txt           record of the min_count error and recalc        ✓
  manifest.json              QA-verified                                     ✓
  commands.txt               versions + seed                                 ✓
  STATUS.txt                 STATUS: DONE
```

STATUS: DONE
