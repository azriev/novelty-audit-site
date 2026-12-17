# Case C11 — "Archaeology + ML": novelty audit of a research direction

Package: "Research-direction audit" (`auditproduct/`). File: `cases/c11.md` (RU source) → EN twin `site_en_pack2/en_pages2/c11_en.md`. Case date: 2026-12-17. EN wave 2.

> **CASE DISCLAIMER (mandatory).** Demonstration case: the client, sources, all numbers, hashes and dates are **synthetic** ([S-demo]/[V]). Format of a deliverable, not the result of a real order. The product has zero real paid cases [S, r4]. Coincidences are accidental.

Label legend: [F] = confirmed in-project, [S] = judgement, [G] = hypothesis/assumption, [V] = fictional training fact, [S-demo] = synthetic demonstration number.

---

## Layer 1. First variant of the audit (base run)

### 1.1 Client brief [V]

```
Order: AUD-2026-047 (demo)
Client: an interdisciplinary archaeology-and-data lab (anonymous, 6 people)
Profile: B (a group before a grant application to an interdisciplinary competition)
Format: full audit $119 [G internal price list №7; RU twin 9 900 ₽]; 50% prepayment [F internal price list §3]
Order date: 2026-08-24; start: 2026-08-26
```

- **Client's verbatim request:** "We apply ML to ceramic classification and settlement layout. Archaeologist reviewers say 'everyone can do this already', ML reviewers say 'this is not ML'. We want a map of who is dense where."
- **Working formulation (agreed):** "Applications of machine learning in archaeological tasks (artifact classification, remote sensing, settlement layout): over-representation of component combinations against a frozen chance baseline in open post-t₀ fixations."
- **Client decision:** the novelty section of the application + the choice of one of three tasks.
- **Dated stream:** the preprint index TrowelML [V] (2016–2026) + the open database of dated publications with finds OpenStrat [V] (2014–2026).
- **Red flags:** the client proposed "using our not-yet-accessible excavation reports" — declined: only open sources [F internal legal framework §3].
- Gates G1.1–G1.4: **GO** [S-demo].

### 1.2 Atom map (dictionary)

Units = components: task (classification/sensing/layout/dating) × data (images/lidar/geophysics/catalogs) × ML mechanic (CNN/transformer/clustering/active learning) × context (region/epoch) [S-demo]. Dictionary from fixations dated ≤ t₀: **166 units** (a narrow field), min_count=8 (fixed in the RR before the reveal), max_ngram=3, sha256 `88d1…5bea`. t₀ = 2022 (F2; scan 2020–2023).

Top-10 atoms pre-t₀:

| # | Atom | pre-t₀ frequency | Agents | Class |
|---|---|---|---|---|
| 1 | ceramics-CNN | 49 | 16 | μ-high |
| 2 | lidar-forest | 43 | 14 | μ-high |
| 3 | layout-detector | 31 | 11 | μ-high |
| 4 | geophysics-fusion | 27 | 9 | μ-high |
| 5 | dating-regression | 22 | 8 | ν-candidate |
| 6 | active-learning labeling | 18 | 7 | ν-candidate |
| 7 | multi-epoch transfer | 15 | 5 | ν-candidate |
| 8 | fragment segmentation | 13 | 5 | μ-high |
| 9 | small-samples augmentation | 12 | 4 | ν-candidate |
| 10 | field-journal OCR | 10 | 3 | ν-candidate |

K2 guard: μ/ν 0.38 → OK [S-demo].

### 1.3 Frozen baseline (RR summary) [V; mechanics F]

```yaml
RR-id: RR-2026-archml-01
status: pre_registered
t0: 2022 (F2); t0-scan: grid 2020–2023, published
lag_zone: [2022-H2, 2023-H1] — excluded
dictionary: 166 units; min_count 8 (fixed before the reveal); sha256 88d1…5bea
measures: {mu: co-occurrence, nu: complement-deficit}
params: {m: 3, k: 3, W: 1y, z_screen: 2.5, z_confirm: 3.0, bh_q: 0.05, max_a: 10}
cohorts: TrowelML × year; OpenStrat × year; adjacent half-years merged
n_min_hard: 10; n_min_work: 30
placebo: {n: 200, criterion: <= 5%}
baseline_pop: snapshot of 52 agents at t₀; sha256 f4c2…9a11
nu_status: applicable
tooling: cli.py PASS; golden/nu/v1 MATCH [F f15/f21/f33]
```

Cohorts [S-demo]: TrowelML×2023 (n=29 — below the working range, kept per the RR), OpenStrat×2023 (n=34), TrowelML×2024 (n=24), OpenStrat×2024 (n=27).

### 1.4 Measurement: top anomalous pairs

Screen z≥2.5 → 5 candidates [S-demo]:

```
K1. "dating-regression" × "fragment segmentation"     obs=9  exp=2.6  z=3.2  cohort: TrowelML 2023
K2. "field-journal OCR" × "active learning"           obs=7  exp=2.1  z=3.0  cohort: TrowelML 2024
K3. "multi-epoch transfer" × "ceramics-CNN"           obs=10 exp=3.4  z=3.1  cohort: OpenStrat 2023
K4. "small-samples augmentation" × "lidar-forest"     obs=8  exp=2.9  z=2.7  cohort: OpenStrat 2024
K5. "layout-detector" × "geophysics-fusion"           obs=11 exp=8.2  z=1.4  cohort: OpenStrat 2023
```

After z=3.0 + BH q=0.05:

| # | Pair | Cohorts ok | Enrich | z(max) | Verdict |
|---|---|---|---|---|---|
| K1 | dating×segmentation | 1 | 3.5× | 3.2 | **not confirmed** (one cohort) |
| K2 | OCR×active learning | 1 | 3.3× | 3.0 | not confirmed |
| K3 | multi-epoch×ceramics | 1 | 2.9× | 3.1 | not confirmed |
| K4 | augmentation×lidar | 1 | 2.8× | 2.7 | not confirmed |
| K5 | layout×geophysics | — | 1.3× | 1.4 | refuted |

No pair reached ≥2 cohorts with confirmation — the success criterion was met by no one [F a10-ngram].

### 1.5 Three artifact checks

1. **Placebo:** 200 pairs → 3 hits (1.5%) ≤ 5% [S-demo] — valid.
2. **Permutation control:** p_perm(K1)=0.011 — a weak signal even before BH; expected in a power-deficient field [S-demo].
3. **Flags + power:** drift 21% — **the population-drift flag is set** (the field grows quickly with new agents) [F a7-counter patch]; bearer 26% in K1 — **the bearer flag is set** (one pioneer laboratory); MDE: only effects ≥3.6× detectable [S-demo]. K2 post-t₀ 0.36 — OK.

### 1.6 Verdict [S-demo; frame F]

**"OVER-REPRESENTATION NOT FOUND; THE FIELD DESCRIBED DESCRIPTOR-wise".** In the tested pairs of open fixations 2023–2024, over-representation against the frozen chance baseline is not confirmed by any combination. At the same time, two flags (drift 21%, bearer 26%) and low power mean: the field is in a "pioneer mapping" phase — a small number of active groups defines the whole structure, and the density statistics are not yet stable [S].

This is NOT "a free field": it is a field where density tests do not yet have a footing. A descriptor map (who, where, how often) was handed over without an occupancy verdict [F №16: "which segments look unoccupied in open data" — with the power caveat].

### 1.7 What the client received [S-demo]

- A 12-page report: a descriptor map of the three tasks (classification — the densest by background frequency; dating — growing; layout — static), the table of 5 candidates with analysis, a page of flags and power.
- A section for the application: the correct formulation "as of the vintage date, over-representation is not established in open data; the field is in a pioneer phase" — instead of the forbidden "the topic is free" [S].
- Appendices: RR.yaml (with a completed status and zero confirmations), dictionary, t0_scan, manifest, commands, baseline_snapshot.
- Upsell white-space 19 900 ₽ [G; EN twin ≈ $249 [G]] — declined; the client scheduled a repeat in 2 vintages [V].

---

## Layer 2. Extension pass — data detail

### 2.1 Full dictionary map [S-demo]

| Class | Units | Share | Examples |
|---|---|---|---|
| tasks | 44 | 27% | classification, sensing, layout, dating |
| data | 47 | 28% | images, lidar, geophysics, catalogs |
| ML mechanics | 42 | 25% | CNN, transformer, clustering, active learning |
| contexts | 24 | 15% | region, epoch, site type |
| other | 9 | 5% | residuals |

Coverage 82% — at the threshold, G4.4 GO with a note. Stop-list: 11 universals ({archaeology, deep learning, dataset…}).

### 2.2 Cohorts [S-demo]

| Cohort | n | Status |
|---|---|---|
| TrowelML×2023 | 29 | below the working range (30–50), kept per the RR with a note |
| OpenStrat×2023 | 34 | OK |
| TrowelML×2024 | 24 | below the working range |
| OpenStrat×2024 | 27 | below the working range |
| museum catalogs×2023 | **5** | **< n_min_hard → closed** (catalogs are digitized without a single dating schedule) |

In total 4 cohorts, three of which are below the working range — a documented weakness of the run [S].

### 2.3 The inflow of new agents (drift) [S-demo]

| Year | Total agents | New after t₀ | Share of new |
|---|---|---|---|
| 2023 | 58 | 6 | 10% |
| 2024 | 71 | 13 | 18% |
| in K1 hits | — | — | 21% |

The inflow of new groups changes the population under one's feet: a classic early-field situation for which the project reference rules set the drift flag [F a7-counter attack 5].

### 2.4 The pioneer bearer [S-demo]

- One pioneer laboratory gave 26% of K1's hits: its publication cycle (2 preprints a year) mechanically creates bundles.
- Robustness without the pioneer: K1's z falls to 2.1 — the signal disappears. Both lines are in the report: "with the pioneer 3.2, without 2.1" [S-demo].

### 2.5 OpenStrat as the second carrier [S-demo]

- OpenStrat dates publications by the field season's year (not by indexing) — a distinctive value: dates closer to the moment of work [V].
- Weakness: irregular digitization (dependent on grant digitization cycles) — missing years. Noted as a limitation [completeness not confirmed].

---

## Layer 3. Extension pass — error and artifact analysis

### 3.1 What could have gone wrong [S]

1. **Interdisciplinary synonymy:** archaeologists and ML authors call the same thing differently ("classification" vs "typology"). Merging by exact lemma only → the dictionary undercounts bundles. Partially mitigated by a manual check of the top-20; full synonymization — not confirmed.
2. **Pioneer domination:** see §2.4 — the case's main artifact; without the robustness check K1 would have "confirmed" erroneously.
3. **A deficit of dated data:** archaeology publishes slowly (monographs take years) — the open stream is shifted relative to the field's actual work [S].
4. **The excavation season:** publications bunch toward winter conferences; half-year merging partially smooths it [S].
5. **The client's "two verdicts at once" expectation:** archaeologist reviewer vs ML reviewer — the auditor explained that the map measures the structure of fixations, not the reviewers' rightness [S].
6. **Interdisciplinary Goodhart:** "let's write the application to please both audiences" — optimization under a metric; warned [F a7-counter].

### 3.2 Red team of the case [F a7-counter; application S]

| Attack | Applicability | Patch |
|---|---|---|
| t₀-scan fitting | an earlier t₀ would have lengthened the window | the scan is published; at t₀=2021 the drift is higher (25%) — the field is even younger, the verdict is the same [S-demo] |
| Attack №5 | dominates in this field | the drift flag is set, not hidden [F patch] |
| Bearer concealment | the pioneer inflates K1 | robustness without the pioneer in the report [S] |
| Selling "not found" as "free" | the main risk | the "pioneer phase ≠ emptiness" page [S] |

### 3.3 "Not confirmed" items of the case [S-demo]

| # | Statement | Status |
|---|---|---|
| 1 | Occupancy/freeness of any task | not determined by the test (power) |
| 2 | Dictionary synonymization across the disciplines | not confirmed, a limitation |
| 3 | OpenStrat completeness (digitization gaps) | not confirmed |
| 4 | Non-open reports (closed excavations) | invisible by the frame |
| 5 | The map's stability beyond the window | outside the vintage |

---

## Layer 4. Extension pass — the "what if" variant [S-demo, counterfactual]

### 4.1 What-if A: the client ordered express (4 900 ₽ [G] in the RU twin; ≈ $59 [G])

1 page without flags and power: "K1 with z=3.2 — almost occupied, K5 — refuted". The client would have concluded "classification+dating is our niche" on a signal that disappears when one pioneer is excluded. Express on pioneer fields is a source of false strategies [S].

### 4.2 What-if B: a dictionary of ML mechanics only (−44 tasks/data units)

Bundles lose the subject axis; only intra-ML pairs remain, trivially frequent. The verdict — "over-representation of trivial pairs", contentless. A demonstration: interdisciplinary novelty lives at the intersection of axes; the dictionary must keep both [S].

### 4.3 What-if C: wait 2 vintages

With a doubled stream [V-extrapolation], the cohorts reach the working range, the drift flag would probably lift, and the test becomes decisive for K1–K3. That is the client's plan; no one can predict the re-run's outcome [F BOARD item 4].

### 4.4 What would have changed in the application

With a "decisive repeat", the novelty section would rely on confirmed/refuted pairs, not on the descriptor. In the main run the application received the honest phrase "the field is in a pioneer phase" — weaker to the ear, but invulnerable to a reviewer with data [S].

---

## Layer 5. How to show the case to a buyer [S]

### 5.1 Resonance points

- Interdisciplinary labs: a double audience of reviewers — the case shows how to speak with data, not evaluations.
- Grant funds: a map of pioneer fields helps funds see where the field has not yet consolidated.
- PhD students: a rare example of a report where "we cannot assert this" is written directly.

### 5.2 What must not be said

- "The niche is free, go in" — directly forbidden by the interpretation [S]; only the §1.6 formulation is allowed.
- "The pioneer laboratory is your enemy" — confrontation outside the subject; the bearer data are neutral [S].
- "A guarantee of the grant" — a forbidden formulation [F internal legal framework §3].

### Appendix: case mini-FAQ

1. **"What is the pioneer phase?"** Few agents, a fast inflow of new ones, density held by individual groups — density tests are unstable [S].
2. **"Why didn't you wait for the data?"** The client's grant deadline; the power is documented [S].
3. **"What about the 'two reviewers'?"** The audit does not judge disciplines — it shows the structure of open fixations [S].
4. **"Are the laboratories real?"** All are fictional [V].
5. **"How is this more useful than a literature review?"** A frozen dictionary, a vintage date, hashes and flags — reproducible and checkable; a review is not [S].

---

## Appendix A. Full T-card of qualification [V]

```
T1 Dated stream: YES; TrowelML (preprints 2016–2026) + OpenStrat
   (publications dated by field season 2014–2026); open [V]
T2 Dictionary: extractable; units = task × data × ML mechanic × context;
   166 units (min_count 8 fixed in the RR before the reveal) [V]
T3 Agents: preprint authors; 52 at t₀; the inflow of new ones is high [V]
T4 Population: ~114 post-t₀ fixations; cohorts 24–34 — THREE below the
   working range (kept per the RR with a note) [V]
T5 Chance: hypergeometric + permutation control [V]
T6 Regime: P→R [G-estimate]
T7 Flags: the field's pioneer phase (drift 21%, bearer 26%); interdisciplinary
   dictionary synonymy — partially resolved, fully not confirmed [S]
Qualification verdict: AUDIT POSSIBLE with a pre-declared low power and
   pioneer flags [V]
```

## Appendix B. Economics of hours (internal accounting, [S-demo])

| Stage | Hours | Comment |
|---|---|---|
| Interview + brief | 2.0 | removing the "judge the reviewers" expectation |
| Qualification | 2.0 | |
| Freeze + RR | 3.0 | |
| Dictionary | 6.5 | a manual synonymy check of two disciplines |
| Baseline | 4.0 | |
| Run + screen | 2.5 | |
| Checks | 4.0 | drift + bearer + MDE |
| Report | 8.0 | |
| QA | 2.0 | |
| Total | 34.5 | timeline 6 working days [F project reference 5–7] |

## Appendix C. Vintage and manifest [V]

```
manifest.json:
  source: trowelml-dump-20260828.tar.gz   sha256 3f71…b9c4
  source: openstrat-export-20260828.csv   sha256 c95a…07e2
  snapshot_id: SNAP-8774
  vintage_date: 2026-08-28
  dictionary_sha256: 88d1…5bea
  baseline_snapshot_sha256: f4c2…9a11
  commands.txt: python 3.11.7, cli.py 1.4.2, seed=20260828
```

## Appendix D. Chapter-8 QA checklist [S-demo]

- [x] Summary ↔ body ↔ appendices
- [x] Disclaimers 1–6 verbatim
- [x] grep of forbidden formulations — clean
- [x] "Pioneer phase ≠ emptiness" — a highlighted page
- [x] Both flags (drift, bearer) — in the summary
- [x] Robustness without the pioneer — both lines (with/without)
- [x] The application formulation cross-checked with project reference №16
- [x] "Not confirmed" — 5 items
- [x] No personal data

## Appendix E. Revision journal

**Revision 1 — the skeptical buyer's eyes [S]:**
1. The interdisciplinary client was lost in z-language — a two-column analysis "what the archaeology reviewer will say / what the ML reviewer will say" was added to each axis of the map (within the data, without judgements of rightness).
2. The pioneer laboratory looked "guilty" — reformulated neutrally: activity concentration is a property of an early field, not a misdemeanor.
3. Removed "the repeat in 2 vintages will show" — replaced with decisiveness conditions.

**Revision 2 — the honesty editor's eyes [S]:**
1. Labeling: 5 places fixed.
2. Checked: "not established" ≠ "free" is not confused anywhere, including the summary.
3. Cross-check with NOTES a8-procedure: the descriptor mode is honestly named descriptor.
4. Checked for the absence of a recommendation "don't compete with the pioneer" — strategy is outside the subject.

## Appendix F. Acceptance mini-dialogue [V]

> **Client:** So no pair confirmed — we are free?
> **Auditor:** No. Freeness is a statement about deficit, and we did not find over-representation in a low-power test on a pioneer field. The report deliberately separates these on two pages.
> **Client:** Then how do we write the application?
> **Auditor:** The skeleton on p. 9: "over-representation is not established in open data as of the vintage date; the field is in a pioneer phase". A skeptical reviewer with data will not break that phrase.

## Appendix G. Case glossary [S]

- **Field season** — the date of archaeological work; the basis of OpenStrat's dating.
- **Pioneer phase** — an early field: few agents, a fast inflow, concentrated hits.
- **Multi-epoch transfer** — transferring ML models between artifact epochs; a ν-candidate.
- **Field-journal OCR** — digitizing handwritten excavation documents; a ν-candidate.

## Appendix H. What this case does NOT prove [S]

1. The freeness of any of the three tasks — the power does not allow it.
2. The completeness of synonymization across the disciplines.
3. The rightness of the archaeology or ML reviewers — outside the subject.
4. The occupancy of closed excavation data.
5. The success of the grant application.

## Appendix I. Dictionary stop-list and synonym policy [S-demo]

Stop-list (11 universals): archaeology, archaeological, deep, learning, neural, dataset, image, classification, survey, site, ancient.

Note: "ceramics-CNN" is a unit (a compound component) despite "classification" being in the stop-list; compound terms with subject load are kept [S].

Synonym policy:
1. Interdisciplinary synonymy ("classification"/"typology") — NOT merged: a risky manual operation; a partial check of the top-20, full — not confirmed.
2. "Lidar"/"laser scanning" — merged at co-occurrence in one title.
3. Site and region names are not units (context metadata).

Granularity: 4 axes; 166 units — a narrow dictionary with min_count=8, fixed in the RR before the reveal [S].

## Appendix J. Cross-check with the project reference

| project reference file | What the case took from it |
|---|---|
| NOTES.md (a8-procedure) | step 5: the descriptor mode is legitimate as a measurer's mode |
| NOTES.md (a7-counter) | attack №5 (drift), bearer, t₀-scan |
| NOTES.md (a7-nmin) | honest power, MDE |
| internal reference §1.5 | disclaimers 1–6 |
| internal rule №16 | "pioneer phase ≠ emptiness" |
| internal legal framework §3 | the refusal of closed excavation reports |
| auditproduct/methodology ch07 | flags and their presentation to the client |

## Appendix K. Typical objections to this case [S]

1. **"Nothing was found — does the method not work?"** — The method worked: it showed that the test has no footing on this field (drift+bearer+power). That is a diagnosis of the field, not of the method [S].
2. **"Is the pioneer laboratory your competitor? Leak it to us?"** — Confrontation is outside the subject; the bearer data are anonymized and serve calibration, not combat.
3. **"A literature review would have been enough."** — A review has no freeze, no vintage date, no criteria; in a dispute with a reviewer it is not checkable [S].
4. **"Why didn't you wait for the full data?"** — The grant deadline; the power is documented, the decisiveness conditions handed over.
5. **"What if the pioneer leaves the field?"** — Then the map rebuilds; that is reflected in the limitations, and a repeat run will decide [S].

## Appendix L. Portability checklist for a real order [S]

- [ ] Assess the field's pioneer-ness BEFORE the run (a drift forecast)
- [ ] Prepare the "with the pioneer/without" robustness in advance
- [ ] Separate "not established" and "free" at the level of section headings
- [ ] Give a two-column analysis for interdisciplinary clients
- [ ] Formulate decisiveness conditions instead of promising repeats

## Appendix M. Order chronology [S-demo]

| Date | Event |
|---|---|
| 2026-08-20 | the laboratory's inbound request; the "use our reports" proposal declined |
| 2026-08-21 | interview; the double reviewer audience fixed in the brief |
| 2026-08-24 | offer; 50% prepayment; G1.1–G1.4 GO |
| 2026-08-26 | the TrowelML + OpenStrat vintage; SNAP-8774 |
| 2026-08-26–27 | t₀-scan 2020–2023; RR-2026-archml-01 frozen |
| 2026-08-27–29 | dictionary of 166 units (min_count 8 before the reveal); synonymy check |
| 2026-08-29 | baseline: 52 agents; 4 cohorts (3 below the working range — marked) |
| 2026-08-31 | run: 5 candidates; none confirmed |
| 2026-09-01 | checks: placebo 3/200; drift 21%; bearer 26%; MDE 3.6× |
| 2026-09-03–07 | the 12-page report + the "pioneer phase ≠ emptiness" page |
| 2026-09-07 | QA; revisions 1–2; sent |
| 2026-09-14 | acceptance; 50% post-payment; the upsell declined [V] |
| 2026-10-01 | the client fixed a plan for a repeat run in 2 vintages [V] |

## Appendix N. Deliverable package contents [S-demo]

```
deliverable_RR-2026-archml-01/
  report.pdf                 12 pages                              ✓
  grant_phrasing.pdf         the application formulation skeleton  ✓
  reviewer_pages.pdf         the two-column axis analysis          ✓
  RR.yaml                    content_hash 5a3f…c8d2                ✓
  dictionary.csv + .sha256   166 units                             ✓
  t0_scan.csv                grid 2020–2023                        ✓
  baseline_snapshot.csv      52 agents                             ✓
  manifest.json              QA-verified                           ✓
  commands.txt               versions + seed                       ✓
  STATUS.txt                 STATUS: DONE
```

STATUS: DONE
