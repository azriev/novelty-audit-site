# Case C02 — "Continuous-monitoring biosensors": novelty audit of a research direction

Package: "Research-direction audit" (`auditproduct/`). File: `cases/c02.md` (RU source) → EN twin `site_en_pack2/en_pages2/c02_en.md`. Case date: 2026-12-17. EN wave 2.

> **CASE DISCLAIMER (mandatory).** Demonstration case: the client, sources, all numbers, hashes and dates are **synthetic** ([S-demo]/[V]). Shows the format of a deliverable, not the result of a real order. The product has zero real paid cases [S, r4]. Any resemblance to real directions is coincidental.

Label legend: [F] = confirmed in-project, [S] = judgement, [G] = hypothesis/assumption, [V] = fictional training fact, [S-demo] = synthetic demonstration number.

---

## Layer 1. First variant of the audit (base run)

### 1.1 Client brief [V]

```
Order: AUD-2026-023 (demo)
Client: research group, med-engineering faculty (anonymous, 7 people)
Profile: B (group before a grant, RSF-class application)
Format: full audit $119 [G internal price list №7; RU twin 9 900 ₽]; 50% prepayment [F internal price list §3]
Order date: 2026-11-20; start: 2026-11-21
```

- **Client's verbatim request:** "We build a wearable sweat-cortisol biosensor. We want to write the novelty section of a grant application and understand: hasn't everyone been doing this for ten years already?"
- **Working formulation (agreed):** "Wearable electrochemical sweat biosensors for hormonal monitoring: over-representation of component combinations (analyte × matrix × wear format) against a frozen chance baseline in post-t₀ publications and patent publications."
- **Client decision:** the "novelty" section of a grant application + choice of a sub-direction.
- **Dated stream:** open preprint index BioSenseLedger [V] (2016–2026) + open feed of patent publications WearPatFeed [V] (filing dates 2015–2026).
- **Red flags:** the client asked to "check the patent cleanliness of our prototype" — reformulated into an open-sources analysis; a legal conclusion is explicitly excluded in writing (§1.5 ch01 flag 1) [F internal legal framework].
- Gates G1.1–G1.4: **GO** after the reformulation [S-demo].

### 1.2 Atom map (dictionary)

Units = system components: analyte × matrix (sweat/tears/interstitial fluid) × format (patch/strap/textile) × signal circuit. Dictionary from fixations dated ≤ t₀: **241 units**, min_count=10, max_ngram=3, sha256 `77b4…19e2` [S-demo]. t₀ = 2022 (F2; rationale — the wave of commercial sweat platforms; full t₀-scan 2020–2023 in Appendix C).

Top-10 atoms pre-t₀:

| # | Atom | pre-t₀ frequency | Agents | Class |
|---|---|---|---|---|
| 1 | glucose-sweat | 63 | 19 | μ-high |
| 2 | sweat-patch | 51 | 15 | μ-high |
| 3 | lactate monitor | 40 | 12 | μ-high |
| 4 | flexible substrate electrode | 34 | 11 | μ-high |
| 5 | cortisol-sweat | 29 | 9 | ν-candidate |
| 6 | tears-analyte | 24 | 8 | ν-candidate |
| 7 | wireless telemetry module | 22 | 7 | μ-high |
| 8 | sweat-rate calibration | 18 | 6 | ν-candidate |
| 9 | multi-wavelength optical chip | 15 | 5 | ν-candidate |
| 10 | hemolysis flag | 10 | 3 | ν-candidate |

K2 guard: rank correlation μ/ν = 0.42 → OK [F §1.2 P09; value S-demo].

### 1.3 Frozen baseline (RR summary) [V; mechanics F-18]

```yaml
RR-id: RR-2026-biosens-01
status: pre_registered
t0: 2022 (F2); t0-scan: grid 2020–2023, published
lag_zone: [2022-H2, 2023-H1] — excluded from observation and background
dictionary: 241 units; sha256 77b4…19e2
measures: {mu: co-occurrence, nu: complement-deficit}
params: {m: 3, k: 3, W: 1y, z_screen: 2.5, z_confirm: 3.0, bh_q: 0.05, max_a: 10}
cohorts: BioSenseLedger × year; WearPatFeed × year; adjacent half-years merged
n_min_hard: 10; n_min_work: 30
placebo: {n: 200, criterion: <= 5%}
baseline_pop: snapshot of 84 agents at t₀; sha256 d01f…44c9
nu_status: applicable
tooling: cli.py PASS; golden/nu/v1 MATCH [F f15/f21/f33]
```

Cohorts [S-demo]: preprints×2023 (n=57), patent publications×2023 (n=48), preprints×2024 (n=39), patents×2024 (n=22 — limited power, MDE stated).

### 1.4 Measurement: top anomalous pairs

Screen z≥2.5 → 6 candidates [S-demo]:

```
K1. "cortisol-sweat" × "sweat-rate calibration"        obs=19 exp=5.2  z=4.2  cohorts: preprints, patents
K2. "cortisol-sweat" × "wireless telemetry module"     obs=15 exp=4.8  z=3.3  cohort: preprints
K3. "tears-analyte" × "flexible substrate electrode"   obs=12 exp=4.1  z=3.1  cohort: preprints
K4. "multi-wavelength optical chip" × "sweat-patch"    obs=9  exp=2.9  z=3.0  cohort: patents
K5. "hemolysis flag" × "cortisol-sweat"                obs=6  exp=2.2  z=2.6  cohort: preprints
K6. "lactate monitor" × "tears-analyte"                obs=7  exp=5.5  z=0.7  cohort: preprints
```

After z=3.0 + BH q=0.05:

| # | Pair | Cohort | Obs | Exp | Enrich | z | BH | Verdict |
|---|---|---|---|---|---|---|---|---|
| K1a | cortisol×calibration | preprints×2023 | 19 | 5.2 | 3.7× | 4.2 | ok | **over-represented** |
| K1b | cortisol×calibration | patents×2023 | 11 | 2.8 | 3.9× | 3.6 | ok | **over-represented** |
| K2 | cortisol×telemetry | preprints×2023 | 15 | 4.8 | 3.1× | 3.3 | fail | not confirmed |
| K3 | tears×electrode | preprints×2023 | 12 | 4.1 | 2.9× | 3.1 | fail | not confirmed |
| K4 | optics×patch | patents×2023 | 9 | 2.9 | 3.1× | 3.0 | fail (at the boundary) | not confirmed |
| K5 | hemolysis×cortisol | preprints×2024 | 6 | 2.2 | 2.7× | 2.6 | fail | not confirmed |
| K6 | lactate×tears | preprints×2024 | 7 | 5.5 | 1.3× | 0.7 | — | refuted |

### 1.5 Three artifact checks

1. **Placebo:** 200 random pairs outside hypotheses → 5 hits (2.5%) ≤ 5% — the test is valid [S-demo].
2. **Permutation control:** 10,000 permutations; p_perm(K1a)=0.002, p_perm(K1b)=0.006 — consistent [S-demo].
3. **Population flags:** drift = 7% (<20%) — not set; bearer: in K1a a single consortium produced 31% of hits — **bearer flag set**, the cluster is marked in the report as "over-representation is partially carried by one agent" [F a7-counter; S-demo].

Lag zone clean; K2 guard post-t₀: 0.44 — OK.

### 1.6 Verdict [S-demo; frame F]

**"TOPIC OCCUPIED" — the core is confirmed.** The combination "cortisol-sweat × sweat-rate calibration" is over-represented in two 2023 cohorts (preprints and patent publications) — hormonal sweat monitoring with calibration is already a formed repertoire cluster, not an empty cell. Additionally: the bearer flag shows the cluster is partially carried by a single consortium — a refinement, not a reversal of the verdict [S].

Honest branches: 4 of 6 candidates not confirmed, 1 refuted. For a grant application this reads as: "we are the first to do cortisol in sweat" — will not survive a reviewer; "we are the first to do X outside the confirmed cluster" — requires a separate test against the application's own dictionary [S]. What is NOT proven: value, patentability, success of the application. Per project reference №16, the report states which segments look occupied in open data as of the data-vintage date — nothing more.

### 1.7 What the client received [S-demo]

- A 12-page report with an occupancy map: dense core (glucose + cortisol + calibration), middle zone (tear analyte), unverified periphery (optical multi-analytes).
- A novelty-skeleton formulation: "unlike the confirmed cluster [list], we test [a pair outside the cluster]" — with a note that novelty itself must survive the reviewer [S].
- Appendices: RR.yaml, dictionary + sha256, t0_scan, manifest, commands, baseline_snapshot.
- Upsell: white-space report on the sensor-matrix class, 19 900 ₽ [G internal price list №9; EN twin ≈ $249 [G]] — **converted** (demo outcome: a second purchase) [V].

---

## Layer 2. Extension pass — data detail

### 2.1 Full dictionary map [S-demo]

| Class | Units | Share | Examples |
|---|---|---|---|
| analytes | 58 | 24% | cortisol-sweat, glucose-sweat, ethanol-sweat |
| matrices / wear formats | 47 | 20% | sweat-patch, wrist strap, tattoo electrode |
| signal circuit | 61 | 25% | telemetry module, amplifier chip, wireless protocol |
| calibration / stability | 39 | 16% | sweat-rate calibration, drift compensation |
| clinical validations | 26 | 11% | cohort plan, IRB phrase |
| other | 10 | 4% | residuals |

Coverage 91% (threshold ≥80%) — G4.4 GO. Stop-list: 18 universals ({sensor, wearable, monitoring, flexible…}).

### 2.2 Cohorts and merging [S-demo]

| Cohort | Cells before merge | After | n | Status |
|---|---|---|---|---|
| preprints×2023 | 4 | 1 | 57 | OK |
| patents×2023 | 4 | 1 | 48 | OK |
| preprints×2024 | 4 | 1 | 39 | OK |
| patents×2024 | 4 | 1 | 22 | OK, limited power |
| clinical journals×2023 | 2 | 1 | **6** | **< n_min_hard → closed** (journals are indexed with a 9–14-month lag [V]) |

The closed cohort explains to the client why "medical journals are silent": the publication lag eats the window, not "the topic is unstudied" [S].

### 2.3 K1 dynamics by half-years [S-demo]

| Period | obs | exp | enrich |
|---|---|---|---|
| 2023-H2 | 9 | 2.4 | 3.8× |
| 2024-H1 | 6 | 1.7 | 3.5× |
| 2024-H2 | 5 | 1.3 | 3.8× |

A stable enrichment level — the cluster is not a "flash" but a regime [S].

### 2.4 Cross-carrier: publications vs patents [S-demo]

- In patent publications K1 is enriched more strongly (3.9×) than in preprints (3.7×) — a typical order for mature engineering fields [S].
- The "tears × electrode" pair exists in preprints (z=3.1 before BH) but not in patents (z=1.4) — a weak signal that academic interest runs ahead of filing activity; marked in the report as "a hypothesis for the next run", not a conclusion [G].

### 2.5 Parameter sensitivity [S-demo]

| Change | Does K1 hold? |
|---|---|
| min_count 10 → 8 | yes (4.2 → 4.0) |
| W 1y → 2y (2024 without the lag zone in background — incorrect; rejected) | — |
| exclusion of the bearer consortium | yes, but z drops to 3.1 and BH is at the boundary — reflected in the report |

The "without bearer" recalculation is a separate post_hoc RR, never mixed into the main verdict [F freeze rule].

---

## Layer 3. Extension pass — error and artifact analysis

### 3.1 What could have gone wrong [S]

1. **Consortium effect:** large med-engineering labs publish in series — one agent produces many hits. Caught by the bearer flag (31%), disclosed in the report rather than hidden.
2. **Clinical journal lag:** had the journal cohort not been closed by n_min_hard, a suppressed observation count would have created a false "hole". Closed honestly [F].
3. **Analyte synonymy:** "hydrocortisone"/"cortisol" — merged only by exact lemma; the pair of unigrams without merging was checked in robustness (the result holds) [S-demo].
4. **Patent dictionary vs scientific:** patent publications are bureaucratic; patent n-grams are longer — max_ngram=3 is identical for both channels, the occurrence-rate difference is absorbed by the cohort block [S].
5. **Double counting of conventions:** a preprint + an article + a patent of one group are three "fixations" of one intent. Agent disambiguation does not remove fixation duplicates; noted as a limitation, not numerically compensated [not confirmed].
6. **Goodhart for the grant:** if the group rewrites the application around the metric and re-runs the audit 5 times — an open contour [F a7-counter attack 1]; the client was warned in writing.

### 3.2 Red team of the case [F a7-counter; application S]

| Attack | Applicability | Patch |
|---|---|---|
| t₀-scan fitting | t₀=2022 is "convenient" | the 2020–2023 scan is published; at t₀=2021 K1 is also confirmed (z=3.4) — the verdict is robust [S-demo] |
| Attack №5 (population) | new labs 2023+ | snapshot of 84 agents at t₀; drift 7% as a separate block [F patch] |
| Atomization freedom | a different cut (analytes only) | gives K1 z=2.9, does not pass — the unpatchable DoF is disclosed [F a8-honest] |
| False legal semantics | "check the cleanliness" | refusal of a legal conclusion; referral to a patent attorney [F internal legal framework] |

### 3.3 "Not confirmed" items of the case [S-demo]

| # | Statement | Status |
|---|---|---|
| 1 | Completeness of WearPatFeed (not all jurisdictions) | not confirmed |
| 2 | Fixation duplicates (preprint/article/patent) | not confirmed, limitation |
| 3 | Closed industrial prototypes | invisible by the frame [F internal legal framework §3] |
| 4 | Clinical value of cortisol tracking | not measured by the audit |
| 5 | Stability of author disambiguation | not confirmed |

---

## Layer 4. Extension pass — the "what if" variant [S-demo, counterfactual]

### 4.1 What-if A: the client arrived expecting a "novelty guarantee"

Flag 2 of §1.5 ch01: after the symmetry explanation the client withdraws the demand — otherwise a refusal. In the counterfactual "not withdrawn" → the order would not have started, no prepayment taken. Sales lesson: the biosensor audience asks for "guarantees" more often than others because of patent fears — prepare the response script in advance [S].

### 4.2 What-if B: a dictionary of analytes only (58 units)

K1 z=2.9 — does not pass confirmation; K2 disappears. The verdict would be "not confirmed: insufficient data". Three cohorts would remain working, but the "analyte × matrix" pair would stop being a unit — and it is exactly what carries the engineering meaning [S]. Lesson: the dictionary must cut the field by system components, not by search convenience.

### 4.3 What-if C: t₀ = 2021

At t₀=2021: dictionary 205 units, lag zone 2021-H2–2022-H1, observation window 2 years. K1 is confirmed (z=3.4), K4 is confirmed (z=3.2, patents). The verdict — "occupied, wider". The chosen t₀=2022 is not the widest; the scan shows the choice did not worsen the client's result [S-demo].

### 4.4 What would have changed in price and timeline

Variant C (more cohorts, a 2-year window) = +1 working day and +0 ₽/+$0 (within the full format) [G]; the express format could not show either the bearer flag or the cross-carrier analysis — the main values of this case [S].

---

## Layer 5. How to show the case to a buyer [S]

### 5.1 Resonance points

- Med-engineering grant groups: "the reviewer will check the literature themselves — come with a map, not with a 'feeling'".
- Teams with a prototype: the honest arrow "legal conclusion — to the attorney" raises trust rather than scaring off [S].
- Bureaus (white-label): the case demonstrates the bearer flag — a level of detail absent from "article lists".

### 5.2 What must not be said

- "We checked patent cleanliness" — forbidden [F internal legal framework §3]; only "an analysis of open publications and patent databases".
- "The topic is certainly occupied everywhere" — the verdict is limited to open sources and the vintage date [F №16].
- The word "guarantee" in any promising sense [F internal legal framework §3].

### Appendix: case mini-FAQ

1. **"What does the bearer flag mean?"** A significant share of the pair's hits was produced by one agent; the over-representation is partially "carried" by it — shown in the report, not hidden [S].
2. **"Why was the journal cohort closed?"** n=6 < the hard minimum of 10; any test there would be noise [F n_min_hard].
3. **"Are the consortia real?"** No, all agents are fictional [V].
4. **"What about medical-data ethics?"** The audit does not work with personal data or closed databases — open fixations only [F internal legal framework §3; BOARD item 2].
5. **"Will you help write the novelty section?"** No — that is co-authorship, outside the subject; we provide the formulation skeleton and sources [S ch01 profile B].

---

## Appendix A. Full T-card of qualification [V]

```
T1 Dated stream: YES; BioSenseLedger (preprints with dates 2016–2026) +
   WearPatFeed (patent publications with filing dates 2015–2026); open [V]
T2 Dictionary: extractable; units = analyte × matrix × format × signal circuit;
   241 units after freeze [V]
T3 Agents: preprint authors (ORCID-like ids) + patent applicants
   (corporate ids); consortia merged manually with a decision journal [V]
T4 Population: ~146 post-t₀ fixations, 84 agents at t₀; 4 cohorts 22–57 [V]
T5 Chance: hypergeometric over cohort blocks + permutation control [V]
T6 Regime: P→R (post-t₀ window ~2 years after the lag zone) [G-estimate]
T7 Flags: journal lag of clinical publications (cohort closed at n_min_hard);
   bearer risk of consortia — materialized in K1a (31%) [S]
Qualification verdict: AUDIT POSSIBLE (full, P→R regime with retro-disclosure) [V]
```

## Appendix B. Economics of hours (internal accounting, [S-demo])

| Stage | Hours | Comment |
|---|---|---|
| Interview + brief | 2.0 | incl. reformulation of "patent cleanliness" |
| Qualification | 2.5 | pre-census of both channels |
| t₀ freeze + RR | 3.0 | scan 2020–2023 |
| Dictionary + sha256 | 7.0 | manual synonym check of analytes |
| Baseline + cohorts | 5.0 | consortium merging |
| Run + screen | 3.0 | |
| Checks | 4.0 | placebo + permutations + bearer analysis |
| 12-page report | 8.5 | |
| QA | 2.5 | |
| Upsell scan (separate RR) | 16.0 | paid separately [V] |
| Main total | 37.5 | timeline 6 working days (project reference 5–7 [F]) |

## Appendix C. Vintage and manifest [V]

```
manifest.json:
  source: biosenseledger-dump-20261118.tar.gz  sha256 e2b4…7710
  source: wearpatfeed-export-20261118.csv      sha256 09f7…d4c3
  snapshot_id: SNAP-8971
  vintage_date: 2026-11-18
  dictionary_sha256: 77b4…19e2
  baseline_snapshot_sha256: d01f…44c9
  commands.txt: python 3.11.7, cli.py 1.4.2, seed=20261118
```

## Appendix D. Chapter-8 QA checklist [S-demo]

- [x] Summary ↔ body ↔ appendices cross-checked
- [x] Disclaimers 1–6 verbatim [F §1.5 skeleton]
- [x] Forbidden formulations: grep clean
- [x] "Not confirmed" — 5 items in one section
- [x] Bearer 31% disclosed twice (results + limitations)
- [x] Journal cohort: closed with the lag explained, not deleted
- [x] Upsell scan filed as a separate RR, not mixed into the main one
- [x] No personal data [F BOARD item 2]

## Appendix E. Revision journal

**Revision 1 — the skeptical buyer's eyes [S]:**
1. The first version did not answer the grant group's main question "what to write in the novelty section" — a formulation skeleton was added, distanced from the confirmed cluster, with the honest note that the final check belongs to the reviewer.
2. The cross-carrier analysis (preprints vs patents) was in an appendix — promoted to the body: the "science runs ahead of filings" difference turned out to be the most quoted spot for the client.
3. Removed the phrase "the market confirms" — replaced with "the fixations show"; the market was not measured.

**Revision 2 — the honesty editor's eyes [S]:**
1. All demo numbers received [S-demo]; two places with unlabeled z-values fixed.
2. Checked that the bearer flag was not softened: "partially carried by one consortium" — kept verbatim.
3. Cross-check with internal legal framework: nowhere is "patent search" presented as our service; the brief's wording is quoted instead.
4. Check "same volume = same price": the upsell scan was priced by the white-space tariff [G internal price list №9].

## Appendix F. Acceptance mini-dialogue [V]

> **Client (PI):** You say cortisol is "occupied". And if we go for tears?
> **Auditor:** The tear analyte is the middle zone of the map: K3 did not pass confirmation in this run, patent activity around it is weak. That is an observation, not an invitation: a conclusion requires a separate RR with a new dictionary.
> **Client:** Why "observation" and not "free"?
> **Auditor:** Because the test measures over-representation, not emptiness. "Free" is a claim about deficit; it has a different procedure and different inference risks.

## Appendix G. Case glossary [S]

- **Sweat-rate calibration** — compensation of signal drift via local secretion; a ν-candidate of the dictionary.
- **Bearer consortium** — a group of agents producing a disproportionate share of a pair's hits.
- **Journal lag** — the indexing delay of clinical publications (9–14 months [V]); the reason the cohort was closed.
- **MDE** — minimal detectable effect at the given power.

## Appendix H. What this case does NOT prove [S]

1. The value / clinical benefit of the confirmed cluster.
2. Patent cleanliness of any solution — see a patent attorney [F internal legal framework].
3. Completeness of the industry (closed prototypes are invisible).
4. That the tear axis is free — deficit was not tested.
5. That the result will replicate on the next vintage.

## Appendix I. Dictionary stop-list and synonym policy [S-demo]

Stop-list (18 universals): sensor, wearable, monitoring, flexible, device, system, health, data, patient, biopotential, signal, platform, prototype, method, approach, wearable-device, biosensor, application.

Synonym policy:
1. Merging by exact lemma; "hydrocortisone"/"cortisol" are separate units (chemically distinct), a footnote in the report.
2. "Sweat"/"perspiration" parallels — separate units; no cross-language merging was performed (not confirmed).
3. Patent bureaucratic tokens ("said", "wherein") were filtered out before the freeze.

Granularity: three-component n-grams at most; longer patent formulas were cut to the component core with a decision journal [S].

## Appendix J. Cross-check with the project reference

| project reference file | What the case took from it |
|---|---|
| NOTES.md (a8-procedure) | 5-step procedure, T0–T7 |
| NOTES.md (a7-counter) | bearer flag, attack №5, t₀-scan |
| NOTES.md (a5-tech) | "over-representation ≠ value" (Fleming 2001) |
| internal reference §1.5 | disclaimers 1–6 |
| internal legal framework | refusal of "patent cleanliness", referral |
| internal rule №16 | verdict wording |
| auditproduct/methodology ch02 | T-card and categorical refusals |

## Appendix K. Typical objections to this case [S]

1. **"A medical topic — you have no right to touch it."** — No license is required: an information-analytical service over open sources; legal and clinical conclusions are not given [F internal legal framework §0].
2. **"A consortium is just one player, why count it?"** — Exactly why the bearer flag at 31% was set and the robustness without the consortium is shown in both lines.
3. **"The journals are silent — so the topic is unstudied."** — The journal cohort was closed because of the indexing lag; "a silent source" ≠ "no work exists" [S].
4. **"Why didn't you take our internal protocols?"** — Closed data are not accepted on principle [F internal legal framework §3].
5. **"Expensive for checking one pair."** — It was not one pair that was checked but a 241-unit dictionary on 4 cohorts with placebo and permutations; one pair is the result, not the scope.

## Appendix L. Portability checklist for a real order [S]

- [ ] Check both carriers for openness and indexing lag BEFORE the offer
- [ ] Decide in advance how consortia are handled (merging + bearer monitoring)
- [ ] Include no legal expectations in the offer, even partial ones
- [ ] In grant cases, prepare the "novelty skeleton" from day one
- [ ] Plan the upsell only after the main run, as a separate RR

## Appendix M. Order chronology [S-demo]

| Date | Event |
|---|---|
| 2026-11-20 | inbound request; "patent cleanliness" flag — reformulation |
| 2026-11-21 | interview; written agreement on the subject; 50% prepayment |
| 2026-11-23 | BioSenseLedger + WearPatFeed vintage; SNAP-8971 |
| 2026-11-23–24 | t₀-scan 2020–2023; RR-2026-biosens-01 frozen |
| 2026-11-24–26 | dictionary of 241 units; analyte synonym check |
| 2026-11-26 | baseline: 84 agents; consortium merging; cohorts |
| 2026-11-27 | run: 6 candidates |
| 2026-11-30 | checks: BH, placebo 5/200, bearer 31% |
| 2026-12-02–04 | 12-page report |
| 2026-12-04 | QA; revisions; sent |
| 2026-12-11 | acceptance; 50% post-payment |
| 2026-12-15 | upsell scan (separate RR) — start [V] |

## Appendix N. Deliverable package contents [S-demo]

```
deliverable_RR-2026-biosens-01/
  report.pdf                 12 pages                      ✓
  novelty_skeleton.pdf       novelty skeleton for the application ✓
  RR.yaml                    content_hash 8f2c…5a10        ✓
  dictionary.csv + .sha256   241 units                     ✓
  t0_scan.csv                grid 2020–2023                ✓
  baseline_snapshot.csv      84 agents                     ✓
  manifest.json              QA-verified                   ✓
  commands.txt               versions + seed               ✓
  STATUS.txt                 STATUS: DONE
```

STATUS: DONE
