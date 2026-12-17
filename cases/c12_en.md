# Case C12 — "Sports analytics": novelty audit of a research direction

Package: "Research-direction audit" (`auditproduct/`). File: `cases/c12.md` (RU source) → EN twin `site_en_pack2/en_pages2/c12_en.md`. Case date: 2026-12-17. EN wave 2.

> **CASE DISCLAIMER (mandatory).** Demonstration case: the client, sources, all numbers, hashes and dates are **synthetic** ([S-demo]/[V]). Format of a deliverable, not the result of a real order. The product has zero real paid cases [S, r4]. Coincidences are accidental.

Label legend: [F] = confirmed in-project, [S] = judgement, [G] = hypothesis/assumption, [V] = fictional training fact, [S-demo] = synthetic demonstration number.

---

## Layer 1. First variant of the audit (base run)

### 1.1 Client brief [V]

```
Order: AUD-2026-050 (demo)
Client: an analytics department of a professional club (anonymous, 4 people)
Profile: V (a team before an internal product for the league)
Format: full audit $119 [G internal price list №7; RU twin 9 900 ₽]; 50% prepayment [F internal price list §3]
Order date: 2026-08-10; start: 2026-08-12
```

- **Client's verbatim request:** "We want to sell the league an injury-prediction product based on load data. Everyone says: 'this topic has been occupied for ten years'. So is it occupied or not — in numbers?"
- **Working formulation (agreed):** "Injury prediction and load management from wearable-sensor data in team sports: over-representation of component combinations against a frozen chance baseline in open post-t₀ fixations."
- **Client decision:** the product launch for the league + a negotiating position with sponsors.
- **Dated stream:** the preprint index MatchPreprint [V] (2014–2026) + the registry of open-source analytics tools SportMetricsFeed [V] (2017–2026).
- **Red flags:** the client asked to "predict who will get injured next season" — prediction is outside the subject [F BOARD item 4]; removed in writing.
- Gates G1.1–G1.4: **GO** [S-demo].

### 1.2 Atom map (dictionary)

Units = components: data source (accelerometer/GPS/video/medical check) × mechanic (threshold model / time series / survival analysis / ML) × goal (injury / recovery / performance) × context (sport / level) [S-demo]. Dictionary from fixations dated ≤ t₀: **224 units**, min_count=10, max_ngram=3, sha256 `d5e0…8f24`. t₀ = 2021 (F2; rationale — the standardization of load metrics; scan 2019–2022).

Top-10 atoms pre-t₀:

| # | Atom | pre-t₀ frequency | Agents | Class |
|---|---|---|---|---|
| 1 | acute-chronic load | 71 | 24 | μ-high |
| 2 | injury-threshold model | 58 | 19 | μ-high |
| 3 | GPS sprint distance | 50 | 17 | μ-high |
| 4 | survival analysis of injuries | 39 | 13 | μ-high |
| 5 | recovery-HRV | 31 | 11 | ν-candidate |
| 6 | video-pose estimation | 26 | 9 | ν-candidate |
| 7 | sleep tracking | 21 | 8 | ν-candidate |
| 8 | load microdosing | 17 | 6 | ν-candidate |
| 9 | autopilot periodization | 13 | 5 | ν-candidate |
| 10 | dog-model (a genre hallucination) | 10 | 3 | ν-candidate |

K2 guard: μ/ν 0.30 → OK [S-demo].

### 1.3 Frozen baseline (RR summary) [V; mechanics F]

```yaml
RR-id: RR-2026-sport-01
status: pre_registered
t0: 2021 (F2); t0-scan: grid 2019–2022, published
lag_zone: [2021-H2, 2022-H1] — excluded
dictionary: 224 units; sha256 d5e0…8f24
measures: {mu: co-occurrence, nu: complement-deficit}
params: {m: 3, k: 3, W: 1y, z_screen: 2.5, z_confirm: 3.0, bh_q: 0.05, max_a: 10}
cohorts: MatchPreprint × year; SportMetricsFeed × year; adjacent half-years merged
n_min_hard: 10; n_min_work: 30
placebo: {n: 200, criterion: <= 5%}
baseline_pop: snapshot of 91 agents at t₀; sha256 6c7d…b3e9
nu_status: applicable
tooling: cli.py PASS; golden/nu/v1 MATCH [F f15/f21/f33]
```

Cohorts [S-demo]: preprints×2022 (n=58), preprints×2023 (n=52), repositories×2022–2023 (merged, n=31), preprints×2024 (n=45).

### 1.4 Measurement: top anomalous pairs

Screen z≥2.5 → 8 candidates [S-demo]:

```
K1. "load microdosing" × "acute-chronic load"               obs=24 exp=6.6  z=4.4  cohorts: preprints 2022, 2023
K2. "sleep tracking" × "recovery-HRV"                       obs=19 exp=5.1  z=4.1  cohorts: preprints 2022, repositories
K3. "video-pose estimation" × "injury-threshold model"      obs=16 exp=4.7  z=3.7  cohort: preprints 2023
K4. "autopilot periodization" × "acute-chronic"             obs=13 exp=3.6  z=3.6  cohort: repositories
K5. "sleep tracking" × "microdosing"                        obs=12 exp=3.9  z=3.4  cohort: preprints 2024
K6. "GPS distance" × "survival analysis"                    obs=21 exp=7.4  z=3.8  cohort: preprints 2022
K7. "HRV" × "injury-threshold"                              obs=14 exp=5.9  z=3.3  cohort: preprints 2023
K8. "video-pose" × "periodization"                          obs=9  exp=7.6  z=0.7  cohort: repositories
```

After z=3.0 + BH q=0.05 (8 candidates):

| # | Pair | Cohorts ok | Enrich | z(max) | Verdict |
|---|---|---|---|---|---|
| K1 | microdosing×a-c load | 2 | 3.6×/3.4× | 4.4 | **over-represented** |
| K2 | sleep×HRV | 2 | 3.7×/3.5× | 4.1 | **over-represented** |
| K6 | GPS×survival | 1 | 2.8× | 3.8 | locally over-represented, the ≥2 criterion unmet |
| K3 | pose×threshold | 1 | 3.4× | 3.7 | not confirmed |
| K4 | periodization×a-c | 1 | 3.6× | 3.6 | not confirmed |
| K5 | sleep×microdosing | 1 | 3.1× | 3.4 | not confirmed |
| K7 | HRV×threshold | 1 | 2.4× | 3.3 | not confirmed |
| K8 | pose×periodization | — | 1.2× | 0.7 | refuted |

### 1.5 Three artifact checks

1. **Placebo:** 200 pairs → 7 hits (3.5%) ≤ 5% [S-demo] — valid; the field is connected, the conclusion's strength is explicitly downgraded in the report [S].
2. **Permutation control:** p_perm(K1)=0.002, p_perm(K2)=0.003 — consistent [S-demo].
3. **Flags:** drift 9% — none; bearer 22% in K2 (a media consortium with open dashboards) — **the bearer flag is set**; K2 post-t₀ 0.33 — OK. Lag zone clean.

### 1.6 Verdict [S-demo; frame F]

**"TOPIC OCCUPIED" — two independent confirmed clusters.** (1) "load microdosing × acute-chronic load" — load management is over-represented in two years of preprints; (2) "sleep tracking × recovery-HRV" — the recovery block is over-represented in academia and in open source simultaneously. The client's intuition "occupied for ten years" is confirmed by the data on both axes [S].

Unverified residuals: video-pose (K3) and proprietary periodization (K4) — confirmed neither as occupied nor as free [S]. Injury predictions for specific players were not given and will not be given [F BOARD item 4].

### 1.7 What the client received [S-demo]

- A 12-page report with a map of axes (load / recovery / video / periodization), two confirmed clusters and a page "what a league product may and may not claim" [S].
- A negotiating document: 1 page for sponsors with the vintage date and hashes — "this is what the field looks like", without promises [S].
- Appendices: RR.yaml, dictionary, t0_scan, manifest, commands, baseline_snapshot.
- Upsell white-space 19 900 ₽ [G; EN twin ≈ $249 [G]] — **converted**: a scan of the "video-pose estimation" class (the client decided to push this axis with a separate report) [V].

---

## Layer 2. Extension pass — data detail

### 2.1 Full dictionary map [S-demo]

| Class | Units | Share | Examples |
|---|---|---|---|
| data sources | 54 | 24% | accelerometer, GPS, video, medical check |
| mechanics | 63 | 28% | threshold models, time series, survival analysis |
| goals | 47 | 21% | injury, recovery, performance |
| contexts | 36 | 16% | sport, level, sex, age groups |
| other | 24 | 11% | data ethics, league rights |

Coverage 91% — G4.4 GO. Stop-list: 15 universals ({injury, athlete, load, sport…}).

### 2.2 Cohorts [S-demo]

| Cohort | Cells | n | Status |
|---|---|---|---|
| preprints×2022 | 4→1 | 58 | OK |
| preprints×2023 | 4→1 | 52 | OK |
| preprints×2024 | 4→1 | 45 | OK |
| repositories×2022–2023 | 8→2 | 31 | OK |
| club medical reports×2023 | — | **2** | **closed at qualification**: closed data [F internal legal framework §3] |

### 2.3 K1 and K2 dynamics by half-years [S-demo]

| Period | K1 obs/exp | K2 obs/exp |
|---|---|---|
| 2022-H2 | 11/3.0 | 9/2.4 |
| 2023-H1 | 8/2.3 | 7/2.0 |
| 2023-H2 | 5/1.7 | 3/1.9 |

K2 in 2023-H2 falls below enrichment (1.6×) — possibly the media peak has passed; no interpretation was given [S].

### 2.4 The media consortium (bearer) [S-demo]

- K2 is held up by a consortium of clubs with open dashboards: 22% of hits.
- Without it: z=3.4 → one cohort. In the report: "the confirmation is robust to excluding the bearer in one of the two windows, not in both" — a precise wording instead of rounding [S].

### 2.5 League data rights [S-demo]

- Club and league streams (player trackers) — owned by the leagues, closed. The open map describes academia and open source, not the internal industry [S].
- This is the key nuance for a club-client: their "occupancy" is invisible from outside — just as their own developments are [S].

---

## Layer 3. Extension pass — error and artifact analysis

### 3.1 What could have gone wrong [S]

1. **The field's connectivity (placebo 3.5%):** sports science writes in series with shared benchmarks; the threshold is passed, but the margin is small — the conclusion's strength is explicitly downgraded in the report [S].
2. **Jargon universals:** "load" occurs everywhere; a stop-list of 15 units removed the background.
3. **The dog-model (a humor atom):** a joke atom of low frequency; kept in the dictionary as a control pair — linked with nothing, as expected [S-demo].
4. **The publication lag of medical journals:** the same problem as in C02; the journal channel was not included, an honest closure [S].
5. **The client's injury prediction:** removed at the interview; the report contains zero predictions, only the field's structure [F BOARD item 4].
6. **Athletes' data ethics:** athletes' personal data — a forbidden zone; work was done only with publication aggregates, no player identified [F BOARD item 2].

### 3.2 Red team of the case [F a7-counter; application S]

| Attack | Applicability | Patch |
|---|---|---|
| t₀-scan fitting | t₀=2021 is convenient | the 2019–2022 scan is published; at t₀=2020 K1/K2 are confirmed too [S-demo] |
| Attack №5 | new consortiums 2022+ | snapshot of 91 agents; drift 9% [F patch] |
| Bearer | the media consortium | flag + robustness, both lines [S] |
| Prediction-selling | "buy an injury prediction" | refusal; the subject is the analysis of open fixations [F BOARD item 4] |

### 3.3 "Not confirmed" items of the case [S-demo]

| # | Statement | Status |
|---|---|---|
| 1 | Occupancy of the clubs' internal industry | invisible (closed data) |
| 2 | The predictive value of any models | outside the subject [F BOARD item 4] |
| 3 | Completeness of MatchPreprint | not confirmed |
| 4 | Dynamics after 2024 | outside the vintage |
| 5 | Sex/age decomposition | not performed (power) |

---

## Layer 4. Extension pass — the "what if" variant [S-demo, counterfactual]

### 4.1 What-if A: the client ordered a white-label scan (4 900 ₽ [G] in the RU twin; ≈ $59 [G])

A frequency top: "acute-chronic" and "GPS distance" — the "everything is occupied" conclusion, same in sign, but without the K2 distinction "academia vs open-source". For the sponsor negotiations the second axis was exactly what mattered: the client's product covers a recovery block that open source is actively assembling as a community — meaning the "uniqueness" weakens not from science but from free analogues [S].

### 4.2 What-if B: a dictionary without the "video" source

K3 disappears entirely; the verdict does not change ("occupied"), but the client loses the basis for a white-space on the video axis — and that is exactly where the upsell went. Lesson: the dictionary's "quiet" axes are not garbage; they provide directions for deep scans [S].

### 4.3 What-if C: t₀ = 2019

Dictionary 196 units; the window 2021–2024. K1: confirmed (4.0/3.6); K2: confirmed; K6: confirmed in 2 cohorts → "occupied, three clusters". An earlier t₀ makes the field look "more occupied" — the method is conservative; that is stated [S-demo].

### 4.4 What would have changed in the league negotiations

With "three clusters" (variant C), the pitch "we are in a free corner" would have died completely; the client would have built the pitch on execution, not novelty. The main run left the video axis unverified — the pitch "novelty in video analytics" is permissible with the mark "not established by the audit data" [S].

---

## Layer 5. How to show the case to a buyer [S]

### 5.1 Resonance points

- Clubs and leagues: "sponsors ask about innovation — show them a map with a date".
- Sports startups: the case explains why "injury prediction" is a red ocean and where the unverified axes are.
- Leagues' medical commissions: a demonstration of ethical boundaries (no personal data) [F BOARD item 2].

### 5.2 What must not be said

- "We'll predict players' injuries" — forbidden [F BOARD item 4].
- "Your product is unique" — outside the subject; only the structure of open fixations [F №16].
- "A guarantee of injury reduction" — a forbidden formulation + outside the subject [F internal legal framework §3].

### Appendix: case mini-FAQ

1. **"Do you work with players' data?"** No: only open publication aggregates; personal data are forbidden [F BOARD item 2].
2. **"So our product is not needed?"** The audit does not evaluate products; it shows the structure of the open field [S].
3. **"Why is a placebo of 3.5% the norm?"** The criterion is ≤5%; the margin is small, so the report's conclusions are marked with reduced strength [S-demo].
4. **"Is the club real?"** No, a demo [V].
5. **"Why is K6 'locally over-represented'?"** It passed z in one cohort; the two-cohort criterion unmet — an honest gradation [F a10-ngram].

---

## Appendix A. Full T-card of qualification [V]

```
T1 Dated stream: YES; MatchPreprint (preprints 2014–2026) +
   SportMetricsFeed (open-source analytics tools 2017–2026); open [V]
T2 Dictionary: extractable; units = source × mechanic × goal × context;
   224 units [V]
T3 Agents: authors + maintainers + media consortiums (merged by the open
   ownership registry) [V]
T4 Population: ~186 post-t₀ fixations, 91 agents; cohorts 31–58 [V]
T5 Chance: hypergeometric + permutation control [V]
T6 Regime: R-type (a mature dense stream, a 3-year window) [G-estimate]
T7 Flags: high field connectivity (placebo 3.5% at the boundary); club data
   closed; athletes' data ethics — zero personal data [F BOARD item 2]
Qualification verdict: AUDIT POSSIBLE (full, the conclusion's strength limited
   by connectivity) [V]
```

## Appendix B. Economics of hours (internal accounting, [S-demo])

| Stage | Hours | Comment |
|---|---|---|
| Interview + brief | 2.0 | removing the "predict injuries" request |
| Qualification | 2.5 | |
| Freeze + RR | 3.0 | |
| Dictionary | 6.5 | jargon universals ("load") |
| Baseline | 5.0 | |
| Run + screen | 3.0 | 8 candidates |
| Checks | 4.0 | the placebo at the boundary + the bearer |
| Report + negotiating page | 9.0 | |
| QA | 2.5 | |
| Total | 37.5 | timeline 6 working days [F project reference 5–7] |

## Appendix C. Vintage and manifest [V]

```
manifest.json:
  source: matchpreprint-dump-20260814.tar.gz    sha256 82bd…5e30
  source: sportmetricsfeed-export-20260814.jsonl sha256 1c6e…a974
  snapshot_id: SNAP-8759
  vintage_date: 2026-08-14
  dictionary_sha256: d5e0…8f24
  baseline_snapshot_sha256: 6c7d…b3e9
  commands.txt: python 3.11.7, cli.py 1.4.2, seed=20260814
```

## Appendix D. Chapter-8 QA checklist [S-demo]

- [x] Summary ↔ body ↔ appendices
- [x] Disclaimers 1–6 verbatim
- [x] grep of forbidden formulations — clean
- [x] Zero predictive formulations (checked by searching "predict", "injury forecast")
- [x] Zero athletes' personal data [F BOARD item 2]
- [x] Placebo 3.5% with the conclusion's strength downgraded — in the summary
- [x] Bearer 22% + robustness, a precise robustness wording
- [x] "Not confirmed" — 5 items
- [x] No personal data

## Appendix E. Revision journal

**Revision 1 — the skeptical buyer's eyes [S]:**
1. The negotiating page for sponsors was initially a list of facts — rewritten into the format "what a league product may claim / may not": it is exactly this page the client showed to third parties.
2. The K2 weakening in 2023-H2 raised the question "has the test broken?" — an explanation added that the numbers are given without interpretation deliberately.
3. Removed "a free corner for video analytics" — replaced with "an unverified axis".

**Revision 2 — the honesty editor's eyes [S]:**
1. Labeling: 4 places fixed.
2. Checked: "occupied" did not turn into "don't enter" — the client's decision is separated [F №16].
3. Ethics check: no athlete/club identifiable; the consortium described anonymously.
4. Disclaimer 1 (not a v3 confirmation) cross-checked verbatim.

## Appendix F. Acceptance mini-dialogue [V]

> **Client:** They tell us: "injury prediction has been occupied for ten years". Did you confirm it?
> **Auditor:** I confirmed the occupancy of two links: load management and the recovery block are over-represented in two cohorts. I did not measure the models' predictive value — that is outside the subject.
> **Client:** And video analytics?
> **Auditor:** An unverified axis: one cohort signal that did not pass the criterion. You ordered a separate deep scan for it — with its own RR and its own freeze.

## Appendix G. Case glossary [S]

- **Acute-chronic load** — the ratio of short-term to chronic load; the K1 axis.
- **HRV** — heart-rate variability; the K2 axis.
- **Microdosing** — distributing small loads; a ν-candidate.
- **Media consortium** — a group of clubs with open dashboards; K2's bearer.

## Appendix H. What this case does NOT prove [S]

1. The predictive value of any models — outside the subject [F BOARD item 4].
2. The occupancy of the clubs' internal industry — closed data.
3. The freeness of the video axis — not tested.
4. Injury reduction from any products.
5. The commercial success of the league product.

## Appendix I. Dictionary stop-list and synonym policy [S-demo]

Stop-list (15 universals): injury, athlete, sport, load, training, team, performance, monitoring, wearable, gps, session, player, match, season, data.

Synonym policy:
1. "Acute-chronic"/"ACWR" — a term ↔ abbreviation merge at co-occurrence; the decision is in the journal.
2. Names of leagues, clubs and athletes — not units and not agents (ethics + personal data [F BOARD item 2]).
3. The joke atom "dog-model" kept as a control pair — linked with nothing, as expected [S-demo].

Granularity: 4 axes; both "data source" and "mechanic" kept — club clients choose solutions at their intersection [S].

## Appendix J. Cross-check with the project reference

| project reference file | What the case took from it |
|---|---|
| NOTES.md (a8-procedure) | the 5-step procedure, the R regime |
| NOTES.md (a7-counter) | attack №5, Goodhart, t₀-scan |
| BOARD item 2 | zero athletes' personal data |
| BOARD item 4 | zero injury predictions |
| internal reference §1.5 | disclaimers 1–6 |
| internal rule №16 | separating the map from the decision |
| internal price list №9 | the white-space upsell on the video axis [G] |

## Appendix K. Typical objections to this case [S]

1. **"A placebo of 3.5% — the test is nearly blind."** — The ≤5% criterion is met; the field's connectivity lowers the strength, and that is said in the summary in one line, not hidden.
2. **"You measured publications, not sport."** — Correct: the subject is open fixations; club data are closed and invisible (limitation №1).
3. **"K6 passed z=3.8 — why is it not confirmed?"** — Locally over-represented: one cohort; the ≥2 criterion [F a10-ngram].
4. **"Why didn't you predict anything?"** — Injury prediction is a forbidden subject [F BOARD item 4]; the audit shows the field's structure, not seasons' outcomes.
5. **"Why do we need a map if we see the field from inside?"** — From inside you see your part of the field; the map shows the open external structure with a date — what investors and the league see [S].

## Appendix L. Portability checklist for a real order [S]

- [ ] Check the field's connectivity pre-census (sports domains are risky)
- [ ] Data ethics: zero personal data, zero club identification
- [ ] Separate over-heated/fresh bundles in the summary
- [ ] Prepare the negotiating page in parallel with the main report
- [ ] Expect a "predict" request — prepare the refusal script in advance

## Appendix M. Order chronology [S-demo]

| Date | Event |
|---|---|
| 2026-08-06 | the club's inbound request; the "predict injuries" request removed in writing |
| 2026-08-07 | interview; the negotiating goal (league + sponsors) fixed |
| 2026-08-10 | offer; 50% prepayment; G1.1–G1.4 GO |
| 2026-08-12 | the MatchPreprint + SportMetricsFeed vintage; SNAP-8759 |
| 2026-08-12–13 | t₀-scan 2019–2022; RR-2026-sport-01 frozen |
| 2026-08-13–15 | dictionary of 224 units; the jargon-universal stop-list |
| 2026-08-15 | baseline: 91 agents; club medical reports closed at qualification |
| 2026-08-17 | run: 8 candidates |
| 2026-08-18 | checks: placebo 7/200 at the boundary; bearer 22%; K2 robustness |
| 2026-08-20–24 | the 12-page report + the negotiating page for sponsors |
| 2026-08-24 | QA; revisions 1–2; sent |
| 2026-08-31 | acceptance; 50% post-payment |
| 2026-09-02 | the white-space upsell on the video axis converted [V] |

## Appendix N. Deliverable package contents [S-demo]

```
deliverable_RR-2026-sport-01/
  report.pdf                 12 pages                              ✓
  sponsors_page.pdf          1 p. "may claim / may not"            ✓
  RR.yaml                    content_hash 7d19…0f83                ✓
  dictionary.csv + .sha256   224 units                             ✓
  t0_scan.csv                grid 2019–2022                        ✓
  baseline_snapshot.csv      91 agents                             ✓
  manifest.json              QA-verified                           ✓
  commands.txt               versions + seed                       ✓
  STATUS.txt                 STATUS: DONE
```

STATUS: DONE
