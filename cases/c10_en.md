# Case C10 — "Food science": novelty audit of a research direction

Package: "Research-direction audit" (`auditproduct/`). File: `cases/c10.md` (RU source) → EN twin `site_en_pack2/en_pages2/c10_en.md`. Case date: 2026-12-17. EN wave 2.

> **CASE DISCLAIMER (mandatory).** Demonstration case: the client, sources, all numbers, hashes and dates are **synthetic** ([S-demo]/[V]). Format of a deliverable, not the result of a real order. The product has zero real paid cases [S, r4]. Coincidences are accidental.

Label legend: [F] = confirmed in-project, [S] = judgement, [G] = hypothesis/assumption, [V] = fictional training fact, [S-demo] = synthetic demonstration number.

---

## Layer 1. First variant of the audit (base run)

### 1.1 Client brief [V]

```
Order: AUD-2026-044 (demo)
Client: an R&D department of a food manufacturer (anonymous, 8 people)
Profile: V (a company before launching a fermentation line)
Format: full audit $119 [G internal price list №7; RU twin 9 900 ₽]; 50% prepayment [F internal price list §3]
Order date: 2026-09-01; start: 2026-09-03
```

- **Client's verbatim request:** "We're launching a line of controlled fermentation of plant-based beverages. Marketing says 'nothing like it exists', the process engineer fears 'everyone can do this'. Who is right?"
- **Working formulation (agreed):** "Controlled fermentation of plant bases (beverages): over-representation of component combinations (culture × substrate × regime × analytics) against a frozen chance baseline in open post-t₀ fixations."
- **Client decision:** the line launch + patent-strategic planning (the legal part — separately, with attorneys).
- **Dated stream:** preprints FoodSciPreprint [V] (2015–2026) + the open registry of production journals TasteHub [V] (2020–2026).
- **Red flags:** the client asked to "check whether we violate others' patents" — a legal conclusion, refused in that part, referral to an attorney [F internal legal framework §0].
- Gates G1.1–G1.4: **GO** [S-demo].

### 1.2 Atom map (dictionary)

Units = components: starter culture/consortium × substrate × regime (temp/time/O₂) × analytics (metabolomics/sensory) × target product [S-demo]. Dictionary from fixations dated ≤ t₀: **208 units**, min_count=10, max_ngram=3, sha256 `2fa9…6d31`. t₀ = 2022 (F2; rationale — the wave of alternative plant bases; scan 2020–2023).

Top-10 atoms pre-t₀:

| # | Atom | pre-t₀ frequency | Agents | Class |
|---|---|---|---|---|
| 1 | oat substrate | 57 | 18 | μ-high |
| 2 | lactobacilli consortium | 49 | 16 | μ-high |
| 3 | sensory-panel assessment | 42 | 14 | μ-high |
| 4 | pH-profile control | 36 | 12 | μ-high |
| 5 | metabolomics fingerprint | 28 | 10 | ν-candidate |
| 6 | pea substrate | 24 | 9 | ν-candidate |
| 7 | post-acidity stabilization | 20 | 7 | ν-candidate |
| 8 | non-traditional yeasts | 17 | 6 | ν-candidate |
| 9 | in-tank carbonation | 14 | 5 | ν-candidate |
| 10 | shelf-life model | 11 | 4 | ν-candidate |

K2 guard: μ/ν 0.32 → OK [S-demo].

### 1.3 Frozen baseline (RR summary) [V; mechanics F]

```yaml
RR-id: RR-2026-food-01
status: pre_registered
t0: 2022 (F2); t0-scan: grid 2020–2023, published
lag_zone: [2022-H2, 2023-H1] — excluded
dictionary: 208 units; sha256 2fa9…6d31
measures: {mu: co-occurrence, nu: complement-deficit}
params: {m: 3, k: 3, W: 1y, z_screen: 2.5, z_confirm: 3.0, bh_q: 0.05, max_a: 10}
cohorts: FoodSciPreprint × year; TasteHub × year; adjacent half-years merged
n_min_hard: 10; n_min_work: 30
placebo: {n: 200, criterion: <= 5%}
baseline_pop: snapshot of 79 agents at t₀; sha256 b8e3…07f5
nu_status: applicable
tooling: cli.py PASS; golden/nu/v1 MATCH [F f15/f21/f33]
```

Cohorts [S-demo]: preprints×2023 (n=46), TasteHub×2023 (n=34), preprints×2024 (n=41), TasteHub×2024 (n=22 — limited power).

### 1.4 Measurement: top anomalous pairs

Screen z≥2.5 → 5 candidates [S-demo]:

```
K1. "non-traditional yeasts" × "pea substrate"             obs=15 exp=3.9  z=3.8  cohorts: preprints 2023, 2024
K2. "metabolomics fingerprint" × "sensory panel"          obs=12 exp=3.6  z=3.4  cohort: preprints 2024
K3. "in-tank carbonation" × "post-acidity stabilization"  obs=9  exp=2.7  z=3.1  cohort: TasteHub 2023
K4. "shelf-life model" × "pH-profile"                     obs=8  exp=2.5  z=3.0  cohort: preprints 2024
K5. "lactobacilli" × "oat substrate"                      obs=26 exp=9.7  z=4.2  cohorts: preprints 2023, TasteHub 2023
```

After z=3.0 + BH q=0.05:

| # | Pair | Cohorts ok | Enrich | z(max) | Verdict |
|---|---|---|---|---|---|
| K5 | lactobacilli×oat | 2 | 2.7×/2.5× | 4.2 | **over-represented** (conservative, over-heated) |
| K1 | non-trad yeasts×pea | 2 | 3.8×/3.3× | 3.8 | **over-represented** |
| K2 | metabolomics×sensory | 1 | 3.3× | 3.4 | not confirmed |
| K3 | carbonation×stabilization | 1 | 3.3× | 3.1 | not confirmed |
| K4 | shelf×pH | 1 | 3.2× | 3.0 | not confirmed |

### 1.5 Three artifact checks

1. **Placebo:** 200 pairs → 4 hits (2.0%) ≤ 5% [S-demo] — valid.
2. **Permutation control:** p_perm(K1)=0.003, p_perm(K5)=0.001 — consistent [S-demo].
3. **Flags:** drift 10% — none; bearer 15% in K1 — none; K5 — 23% (three classic laboratories) — **the bearer flag is set on K5**, which strengthens the "over-heated background" interpretation [S-demo]; K2 post-t₀ 0.35 — OK. Lag zone clean.

### 1.6 Verdict [S-demo; frame F]

**"PARTIALLY OCCUPIED: the classic is over-represented, and the fresh axis is occupied too".** (1) K5 "lactobacilli × oat substrate" — a conservative bundle, over-heated already before t₀: the classic of the genre; "we are the first in oat fermentation" will not pass [S]. (2) K1 "non-traditional yeasts × pea substrate" — the unexpected one: a fresh, seemingly niche axis is already over-represented in two cohorts [S]. K2–K4 (analytics and regime) — not confirmed.

For the client's decision: the marketing claim "nothing like it exists" is not confirmed on either axis; the engineer's skepticism "everyone can do this" is partially confirmed — in the classic yes, in analytics unproven [S]. Patent-strategic conclusions — with attorneys [F].

### 1.7 What the client received [S-demo]

- A 12-page report: a map of substrates/cultures/regimes; two over-represented bundles; three unverified; 4 "holes" with the artifact block (closed production journals of large players — the main one).
- Appendices: RR.yaml, dictionary, t0_scan, manifest, commands, baseline_snapshot.
- Upsell white-space 19 900 ₽ [G; EN twin ≈ $249 [G]] — postponed; the client chose an internal R&D check of the K2 axis until the next data release [V].

---

## Layer 2. Extension pass — data detail

### 2.1 Full dictionary map [S-demo]

| Class | Units | Share | Examples |
|---|---|---|---|
| cultures/consortiums | 58 | 28% | lactobacilli, non-trad yeasts, co-cultures |
| substrates | 47 | 23% | oat, pea, almond, buckwheat |
| regimes | 44 | 21% | pH-profile, temp curves, O₂ regimes |
| analytics | 33 | 16% | metabolomics, sensory, shelf models |
| target products | 19 | 9% | beverage, yogurt alternative, kefir-style |
| other | 7 | 3% | residuals |

Coverage 89% — G4.4 GO. Stop-list: 13 universals ({fermentation, probiotic, plant, beverage…}).

### 2.2 Cohorts [S-demo]

| Cohort | Cells | n | Status |
|---|---|---|---|
| preprints×2023 | 4→1 | 46 | OK |
| preprints×2024 | 4→1 | 41 | OK |
| TasteHub×2023 | 4→1 | 34 | OK |
| TasteHub×2024 | 4→1 | 22 | OK, limited power |
| industrial patents×2023 | 4→1 | **9** | **< n_min_hard → closed** |

### 2.3 K1 and K5 dynamics by half-years [S-demo]

| Period | K1 obs/exp | K5 obs/exp |
|---|---|---|
| 2023-H2 | 8/2.1 | 12/4.4 |
| 2024-H1 | 5/1.6 | 9/3.7 |
| 2024-H2 | 2/1.2 | 5/3.3 |

K1: weakening (a possible "peak-and-decline" — not claimed); K5: a stable background [S].

### 2.4 TasteHub production journals [S-demo]

- A crowdsourced registry of micro-producers' journals: dated batch records. The sample bias is obvious: the craft segment, small batches; large plants do not journal openly [S].
- Rule: no conclusions about "the industry" are drawn from TasteHub; only about the open segment [S].

### 2.5 Sensitivity [S-demo]

| Change | K1 | K5 |
|---|---|---|
| min_count 10→8 | yes (3.8→3.6) | yes (4.2→4.0) |
| without TasteHub | yes, but the ≥2-cohorts criterion holds on two years of preprints | yes |
| W 1y→2y | yes | yes |

---

## Layer 3. Extension pass — error and artifact analysis

### 3.1 What could have gone wrong [S]

1. **Sensory universals:** "taste", "flavor" — everywhere; a stop-list of 13 phrases removed the background [S].
2. **Product jargon:** "kefir-style" — a product label, not a component; checked manually: kept as a target product, not as a mechanic [S].
3. **The craft bias of TasteHub:** the only "production" carrier is amateur; the open map is skewed toward craft. Disclosed directly [S].
4. **Regional cuisine:** substrates are culture-dependent (oat — the North, coconut — the South); a global dictionary mixes local trends. Year-based cohort blocks do not remove this; the limitation is noted [S].
5. **The client's question about others' patents:** refusal + referral; fixed in the brief so as not to be "lost" in the correspondence [F internal legal framework §0].
6. **Marketing Goodhart:** if the brand team generates "unique" bundles to fit the report's metric and re-runs the audit — an open contour; warned [F a7-counter].

### 3.2 Red team of the case [F a7-counter; application S]

| Attack | Applicability | Patch |
|---|---|---|
| t₀-scan fitting | t₀=2022 is convenient | the 2020–2023 scan is published; at t₀=2021 K1 is confirmed in 1 cohort — the verdict would have been milder; the t₀ choice is justified by the regulatory wave, not the result [S-demo] |
| Attack №5 | new micro-producers 2023+ | snapshot of 79 agents; drift 10% [F patch] |
| Sensory circularity | "sensory panel" everywhere | stop-list + K2 [S] |
| Selling K1's "freshness" to the client as a promise | K1 is occupied! | honest presentation: K1 is confirmed occupancy, not an invitation [S] |

### 3.3 "Not confirmed" items of the case [S-demo]

| # | Statement | Status |
|---|---|---|
| 1 | Occupancy of large manufacturers | invisible (journals closed) |
| 2 | Freeness of the analytics axis (K2) | not tested for deficit |
| 3 | Regional decomposition | not performed (power) |
| 4 | Patent cleanliness of any solution | outside the subject [F internal legal framework] |
| 5 | Dynamics after 2024 | outside the vintage |

---

## Layer 4. Extension pass — the "what if" variant [S-demo, counterfactual]

### 4.1 What-if A: the client ordered express (4 900 ₽ [G] in the RU twin; ≈ $59 [G])

A frequency top: "oat" and "lactobacilli" — the conclusion "oat fermentation is overcrowded". True for K5, but K1 ("pea × non-trad yeasts"), the one most important for the client's strategy (the pea line!), would not have made the frequency top at all — and the client would have launched the pea line with a false confidence in its emptiness. The full audit caught occupancy exactly where the client did not expect it [S].

### 4.2 What-if B: a dictionary without target products (−19 units)

K1/K5 do not change (their axes are culture/substrate), but the "holes" lose their product anchor: the client could not map cells onto their own line. Lesson: the product axis is needed for applicability, even if statistically "quiet" [S].

### 4.3 What-if C: t₀ = 2021

Dictionary 187 units; K1 confirmed in 1 cohort (2023) — a verdict of "the classic is occupied, the fresh axis undetermined". The client would have received a less alarming but also less informative map. The main t₀=2022 gave a harsher and more useful result — and the scan shows it was not fitting [S-demo].

### 4.4 What would have changed in the line launch

With the verdict "the fresh axis undetermined" (variant C), the client would probably have launched the pea line without a recipe revision. The main run pushed toward developing a second background culture — as an R&D hypothesis, not a promise of distinctness [V].

---

## Layer 5. How to show the case to a buyer [S]

### 5.1 Resonance points

- Food R&D: "marketing and the engineer argue in words — show both of them a table".
- Craft producers: the TasteHub mechanics demonstrate work with unusual open carriers.
- Brand teams: the case teaches that "uniqueness" is checked against fixations, not feelings.

### 5.2 What must not be said

- "We'll check that you don't violate patents" — a legal conclusion, forbidden [F internal legal framework §0].
- "Your line is unique" — outside the subject; allowed: "your bundle is/is not over-represented in open fixations" [F №16].
- "A guarantee of sensory distinctness" — both outside the subject and a forbidden formulation [F internal legal framework §3].

### Appendix: case mini-FAQ

1. **"Why is K5 'over-heated' a bad thing?"** It was frequent already before t₀: not news, but background; included in the map for completeness [S].
2. **"Are craft journals representative?"** No, and it was not claimed: conclusions are limited to the open segment [S].
3. **"Are the brands real?"** All are fictional [V].
4. **"Will you help with the recipe?"** No — that is technology consulting, not an audit [S].
5. **"Why isn't the placebo 0/200?"** The project criterion is ≤5%; 4/200 is normal; the 0/200 reference is the ideal-stand benchmark [F f15; S-demo].

---

## Appendix A. Full T-card of qualification [V]

```
T1 Dated stream: YES; FoodSciPreprint (preprints 2015–2026) +
   TasteHub (a crowdsourced registry of production journals, 2020–2026); open [V]
T2 Dictionary: extractable; units = culture × substrate × regime × analytics ×
   target product; 208 units [V]
T3 Agents: preprint authors + TasteHub micro-producers; the craft bias of the
   channel accounted for in the limitations [V]
T4 Population: ~143 post-t₀ fixations, 79 agents; cohorts 22–46 [V]
T5 Chance: hypergeometric + permutation control [V]
T6 Regime: P→R [G-estimate]
T7 Flags: the craft bias of TasteHub; the regional dependence of substrates;
   sensory universals (removed by the stop-list) [S]
Qualification verdict: AUDIT POSSIBLE (full, P→R regime) [V]
```

## Appendix B. Economics of hours (internal accounting, [S-demo])

| Stage | Hours | Comment |
|---|---|---|
| Interview + brief | 2.0 | the refusal of "checking others' patents" |
| Qualification | 2.0 | |
| Freeze + RR | 3.0 | |
| Dictionary | 6.5 | jargon analysis ("kefir-style") |
| Baseline | 4.0 | |
| Run + screen | 2.5 | |
| Checks | 3.5 | the bearer of K5 (three classic laboratories) |
| Report | 8.0 | |
| QA | 2.5 | |
| Total | 34.5 | timeline 6 working days [F project reference 5–7] |

## Appendix C. Vintage and manifest [V]

```
manifest.json:
  source: foodscipreprint-dump-20260907.tar.gz  sha256 71aa…93d5
  source: tastehub-export-20260907.csv          sha256 e08c…52b7
  snapshot_id: SNAP-8788
  vintage_date: 2026-09-07
  dictionary_sha256: 2fa9…6d31
  baseline_snapshot_sha256: b8e3…07f5
  commands.txt: python 3.11.7, cli.py 1.4.2, seed=20260907
```

## Appendix D. Chapter-8 QA checklist [S-demo]

- [x] Summary ↔ body ↔ appendices
- [x] Disclaimers 1–6 verbatim
- [x] grep of forbidden formulations — clean
- [x] K5 marked "conservative/over-heated" in the summary, not only in the body
- [x] The craft bias of TasteHub — in the summary and limitations
- [x] Zero legal formulations (checked by searching "violate", "cleanliness")
- [x] "Not confirmed" — 5 items
- [x] No personal data

## Appendix E. Revision journal

**Revision 1 — the skeptical buyer's eyes [S]:**
1. The "marketing vs engineer" conflict was the background — a summary page "both positions in numbers" was added: marketing is shown that both axes are occupied; the engineer, that analytics is unproven.
2. K1 ("pea × yeasts") was initially drowning in the table — raised with an explicit comment: this is the axis the client was going to enter, and it is occupied.
3. The phrase "the window of opportunity is closing" was removed — a temporal promise.

**Revision 2 — the honesty editor's eyes [S]:**
1. Labeling: 4 places fixed.
2. Checked that the "over-heated" K5 was not presented as an argument against the launch — it is background, not a verdict.
3. Cross-check with internal legal framework §0: the patent-legal part is explicitly moved outside the frame with a referral to attorneys.
4. Disclaimer 5 present; partial occupancy is not smoothed into "everything is fine".

## Appendix F. Acceptance mini-dialogue [V]

> **The client's engineer:** I told you — everyone can do this.
> **Auditor:** Half right: the classic (lactobacilli × oat) is over-represented — yes. But in analytics (metabolomics × sensory) there is no confirmation — though no refutation either: one cohort.
> **Marketer:** So we are unique?
> **Auditor:** The data do not say that. They say: both of your planned axes are already over-represented in open fixations. What to do with that is your decision.

## Appendix G. Case glossary [S]

- **Starter consortium** — a combination of cultures; a dictionary axis.
- **Post-acidity** — acidity growth after packaging; a ν-candidate.
- **Craft bias** — the skew of open data toward micro-producers.
- **Over-heated pair** — a combination frequent before t₀; the map's background.

## Appendix H. What this case does NOT prove [S]

1. The uniqueness of the client's line — outside the subject.
2. The occupancy of large manufacturers — invisible.
3. The patent cleanliness of recipes — with attorneys [F].
4. The sensory superiority of any solutions.
5. The freeness of the analytics axis — not tested for deficit.

## Appendix I. Dictionary stop-list and synonym policy [S-demo]

Stop-list (13 universals): fermentation, probiotic, plant-based, beverage, food, culture, bacteria, flavor, taste, product, process, quality, functional.

Synonym policy:
1. "Lactobacilli"/"Lactobacillus" — a lemma ↔ abbreviation merge; genus/species names are not mixed.
2. "Kefir-style"/"yogurt alternative" — units of the "target product" class; they do not participate in μ as mechanics but are kept for anchoring to the client's line [S].
3. Sensory terms ("taste", "flavor", "aftertaste") — stop-list: universals of the field.

Granularity: 5 axes; the product axis kept despite its statistical "quietness" — for the map's applicability (what-if B) [S].

## Appendix J. Cross-check with the project reference

| project reference file | What the case took from it |
|---|---|
| NOTES.md (a8-procedure) | the 5-step procedure |
| NOTES.md (a7-counter) | attack №5, the Goodhart warning |
| internal reference §1.5 | disclaimers 1–6 |
| internal legal framework §0 | the refusal of "others' patents", referral |
| internal rule №16 | the verdict wording |
| internal price list §2 | same scope = same price on all channels |
| auditproduct/methodology ch04 | stop-lists and synonymy |

## Appendix K. Typical objections to this case [S]

1. **"Craft journals are not science; why include them?"** — A second carrier gives a cross-check of cohorts; the channel bias is described and forbids industrial conclusions — but allows testing the pairs' robustness [S].
2. **"K5 is confirmed — so the oat topic is dead?"** — K5 is over-heated background, frequent before t₀; "occupied by the classic" ≠ "no room for execution" — the audit does not evaluate execution [S].
3. **"Why didn't you say anything about competitors' patents?"** — Legal analysis is outside the subject; the referral to an attorney is fixed in the brief [F internal legal framework §0].
4. **"Give us results by region."** — Regional decomposition was not performed due to power; included in "not confirmed" №3.
5. **"The sensory panel is everywhere — your dictionary is bad."** — The opposite: the universal was filtered by the stop-list; measurable components remained in the dictionary, and the K2 guard confirmed the measures' separability.

## Appendix L. Portability checklist for a real order [S]

- [ ] Analyze jargon ("kefir-style") manually before the freeze
- [ ] Check the bias of crowdsourced carriers before the start
- [ ] Keep product axes for applicability, even if statistically quiet
- [ ] Prepare the "both positions in numbers" summary for intra-corporate disputes
- [ ] Patent-legal questions — immediately outside the frame, in writing

## Appendix M. Order chronology [S-demo]

| Date | Event |
|---|---|
| 2026-08-30 | the food manufacturer's R&D inbound request |
| 2026-08-31 | interview; the "marketing vs engineer" conflict fixed as the subject |
| 2026-09-01 | the refusal of "checking others' patents" + attorney referral; 50% prepayment |
| 2026-09-03 | the FoodSciPreprint + TasteHub vintage; SNAP-8788 |
| 2026-09-03–04 | t₀-scan 2020–2023; RR-2026-food-01 frozen |
| 2026-09-04–06 | dictionary of 208 units; jargon analysis ("kefir-style") |
| 2026-09-06 | baseline: 79 agents; cohorts; the patent cohort closed (n=9 < 10) |
| 2026-09-07 | run: 5 candidates |
| 2026-09-08 | checks: BH, placebo 4/200, permutations, the bearer of K5 23% |
| 2026-09-10–14 | the 12-page report + the "both positions in numbers" summary |
| 2026-09-14 | QA; revisions 1–2; sent |
| 2026-09-21 | acceptance; 50% post-payment |
| 2026-09-24 | the white-space upsell postponed: the client chose an internal check of the K2 axis [V] |

## Appendix N. Deliverable package contents [S-demo]

```
deliverable_RR-2026-food-01/
  report.pdf                 12 pages                              ✓
  positions_summary.pdf      the "both positions in numbers" summary ✓
  RR.yaml                    content_hash 9c7d…4e15                ✓
  dictionary.csv + .sha256   208 units                             ✓
  t0_scan.csv                grid 2020–2023                        ✓
  baseline_snapshot.csv      79 agents                             ✓
  manifest.json              QA-verified                           ✓
  commands.txt               versions + seed                       ✓
  STATUS.txt                 STATUS: DONE
```

STATUS: DONE
