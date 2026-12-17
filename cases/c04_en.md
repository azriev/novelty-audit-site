# Case C04 — "Educational technology": novelty audit of a research direction

Package: "Research-direction audit" (`auditproduct/`). File: `cases/c04.md` (RU source) → EN twin `site_en_pack2/en_pages2/c04_en.md`. Case date: 2026-12-17. EN wave 2.

> **CASE DISCLAIMER (mandatory).** Demonstration case: the client, sources, all numbers, hashes and dates are **synthetic** ([S-demo]/[V]). Format of a deliverable, not the result of a real order. The product has zero real paid cases [S, r4]. Coincidences are accidental.

Label legend: [F] = confirmed in-project, [S] = judgement, [G] = hypothesis/assumption, [V] = fictional training fact, [S-demo] = synthetic demonstration number.

---

## Layer 1. First variant of the audit (base run)

### 1.1 Client brief [V]

```
Order: AUD-2026-029 (demo)
Client: PhD candidate at a pedagogical university (anonymous) + academic supervisor as co-decision-maker
Profile: A (a candidate before choosing a topic)
Format: full audit $119 [G internal price list №7; RU twin 9 900 ₽]; 50% prepayment [F internal price list §3]
Order date: 2026-10-27; start: 2026-10-29
```

- **Client's verbatim request:** "I want to write about AI grading of written work, but I'm afraid: it seems everything has been written already. Maybe take something about AI lesson planning?"
- **Working formulation (agreed):** "Generative-AI tools in assessment and lesson planning: over-representation of component combinations against a frozen chance baseline in open post-t₀ fixations."
- **Client decision:** the choice of a dissertation topic + the justification section.
- **Dated stream:** releases of open educational platforms EduStack [V] (2020–2026, second-level dates) + preprints TeachArXiv [V] (2018–2026).
- **Red flags:** the client wanted "a list of free topics for 10 years ahead" — the expectation was reframed: the audit gives the state of sources as of a date, not a forecast [F BOARD item 4]; removed at the interview.
- Gates G1.1–G1.4: **GO** [S-demo].

### 1.2 Atom map (dictionary)

Units = components: function (assessment / planning / content / feedback) × subject (teacher / student / admin) × AI mechanics (generation / classification / retrieval) × context (K-12 / higher-ed / corporate) [S-demo]. Dictionary from fixations dated ≤ t₀: **203 units**, min_count=10, max_ngram=3, sha256 `1f6e…9a44`. t₀ = 2023 (F2; the year of mass release of generative tools; scan 2021–2024).

Top-10 atoms pre-t₀:

| # | Atom | pre-t₀ frequency | Agents | Class |
|---|---|---|---|---|
| 1 | essay auto-grading | 58 | 17 | μ-high |
| 2 | generated-text detector | 46 | 14 | μ-high |
| 3 | personal learning path | 39 | 12 | μ-high |
| 4 | assignment generator | 35 | 11 | μ-high |
| 5 | lesson-plan generator | 27 | 9 | ν-candidate |
| 6 | feedback tutor | 24 | 8 | ν-candidate |
| 7 | adaptive test | 21 | 7 | μ-high |
| 8 | teacher-workload analytics | 16 | 6 | ν-candidate |
| 9 | academic-integrity policy | 13 | 5 | ν-candidate |
| 10 | accessibility adaptation | 11 | 4 | ν-candidate |

K2 guard: μ/ν rank correlation 0.33 → OK [S-demo].

### 1.3 Frozen baseline (RR summary) [V; mechanics F]

```yaml
RR-id: RR-2026-edtech-01
status: pre_registered
t0: 2023 (F2); t0-scan: grid 2021–2024, published
lag_zone: [2023-H2, 2024-H1] — excluded
dictionary: 203 units; sha256 1f6e…9a44
measures: {mu: co-occurrence, nu: complement-deficit}
params: {m: 3, k: 3, W: 1y, z_screen: 2.5, z_confirm: 3.0, bh_q: 0.05, max_a: 10}
cohorts: EduStack × year; TeachArXiv × year; adjacent half-years merged
n_min_hard: 10; n_min_work: 30
placebo: {n: 200, criterion: <= 5%}
baseline_pop: snapshot of 71 agents at t₀; sha256 3bd9…c07e
nu_status: applicable
tooling: cli.py PASS; golden/nu/v1 MATCH [F f15/f21/f33]
```

Cohorts [S-demo]: EduStack×2024 (n=48), TeachArXiv×2024 (n=41), EduStack×2025 (n=39), TeachArXiv×2025 (n=28 — limited power).

### 1.4 Measurement: top anomalous pairs

Screen z≥2.5 → 6 candidates [S-demo]:

```
K1. "lesson-plan generator" × "teacher-workload analytics"   obs=16 exp=4.4  z=4.0  cohorts: EduStack 2024, 2025
K2. "generated-text detector" × "academic integrity"         obs=13 exp=3.8  z=3.7  cohort: TeachArXiv 2024
K3. "feedback tutor" × "accessibility adaptation"            obs=10 exp=3.1  z=3.2  cohort: EduStack 2024
K4. "essay auto-grading" × "lesson-plan generator"           obs=9  exp=2.7  z=3.1  cohort: TeachArXiv 2024
K5. "adaptive test" × "teacher-workload analytics"           obs=7  exp=2.4  z=2.8  cohort: EduStack 2025
K6. "assignment generator" × "accessibility adaptation"      obs=8  exp=6.2  z=0.9  cohort: EduStack 2024
```

After z=3.0 + BH q=0.05:

| # | Pair | Cohort | Obs | Exp | Enrich | z | BH | Verdict |
|---|---|---|---|---|---|---|---|---|
| K1a | plan×workload | EduStack×2024 | 16 | 4.4 | 3.6× | 4.0 | ok | **over-represented** |
| K1b | plan×workload | EduStack×2025 | 12 | 3.3 | 3.6× | 3.5 | ok | **over-represented** |
| K2 | detector×integrity | TeachArXiv×2024 | 13 | 3.8 | 3.4× | 3.7 | ok | **over-represented** (1 cohort — flagged) |
| K3 | tutor×accessibility | EduStack×2024 | 10 | 3.1 | 3.2× | 3.2 | fail | not confirmed |
| K4 | essay×plan | TeachArXiv×2024 | 9 | 2.7 | 3.3× | 3.1 | fail | not confirmed |
| K5 | test×workload | EduStack×2025 | 7 | 2.4 | 2.9× | 2.8 | fail | not confirmed |
| K6 | assignments×accessibility | EduStack×2024 | 8 | 6.2 | 1.3× | 0.9 | — | refuted |

Honesty note: K2 passed BH in one cohort; per the project reference, "confirmation" requires ≥2 cohorts, so in the summary K2 is marked "locally over-represented, success criterion not met" [F a10-ngram; S-demo].

### 1.5 Three artifact checks

1. **Placebo:** 200 pairs → 3 hits (1.5%) ≤ 5% [S-demo] — valid.
2. **Permutation control:** p_perm(K1a)=0.004, p_perm(K1b)=0.008, p_perm(K2)=0.005 — consistent [S-demo].
3. **Flags:** drift 15% (<20%) — none; bearer 24% in K1a (one platform vendor produced a quarter of the hits) — **bearer flag set**, the cluster marked "partially carried by one vendor" [S-demo]; K2 post-t₀ 0.37 — OK. Lag zone clean.

### 1.6 Verdict [S-demo; frame F]

**"AN OCCUPIED CORE, AN UNCONFIRMED PERIPHERY."** For the dissertation decision this reads as:
- The topic "AI grading of written work" is **dense**: auto-grading and detectors are over-represented (K1, K2); entering there with "yet another grader" means competing with a confirmed cluster [S].
- The topic "AI lesson planning" is **partially occupied from an unexpected side**: it is not plan generation itself that is occupied (a descriptor background), but its link with teacher-workload analytics (K1) [S].
- "Free topics for 10 years" were neither issued nor promised by the audit [F BOARD item 4].

What is NOT proven: that the unconfirmed periphery is free, valuable, or feasible [F guide, boundaries]. Per project reference №16, the report states which segments look occupied or unoccupied in open data as of the data-vintage date.

### 1.7 What the client received [S-demo]

- A 12-page report + a sources appendix (for the supervisor).
- Three candidate-topic formulations with fixations: "inside the confirmed cluster" / "at the boundary" / "outside the confirmed periphery" — with the honest note that the periphery was not tested for emptiness, only for over-representation [S].
- Appendices: RR.yaml, dictionary, t0_scan, manifest, commands, baseline_snapshot.
- Upsell white-space 19 900 ₽ [G; EN twin ≈ $249 [G]] — declined (a PhD student's budget); instead the client took the recommendation to repeat the scan before the pre-defense (a separate order) [V].

---

## Layer 2. Extension pass — data detail

### 2.1 Full dictionary map [S-demo]

| Class | Units | Share | Examples |
|---|---|---|---|
| functions | 62 | 31% | grading, planning, content, feedback |
| subjects | 34 | 17% | teacher, student, head teacher, parent |
| AI mechanics | 48 | 24% | generation, classification, retrieval, agency |
| contexts | 29 | 14% | K-12, higher ed, corporate learning |
| effect metrics | 21 | 10% | attainment, workload, engagement |
| other | 9 | 4% | residuals |

Coverage 92% — G4.4 GO. Stop-list: 17 universals ({ai, education, learning, student…}).

### 2.2 Cohorts [S-demo]

| Cohort | Cells | n | Status |
|---|---|---|---|
| EduStack×2024 | 4→1 | 48 | OK |
| EduStack×2025 | 4→1 | 39 | OK |
| TeachArXiv×2024 | 4→1 | 41 | OK |
| TeachArXiv×2025 | 4→1 | 28 | OK, limited power (MDE stated) |
| school LMS logs×2024 | — | **4** | **closed at qualification**: logs are not public — the stream is not open [F internal legal framework §3] |

The fifth row is an important demo element: the client offered "data from our school" — a closed source, declined before the start [S ch01 §1.5 flag 4].

### 2.3 K1 dynamics by half-years [S-demo]

| Period | obs | exp | enrich |
|---|---|---|---|
| 2024-H2 | 9 | 2.5 | 3.6× |
| 2025-H1 | 7 | 1.9 | 3.7× |
| 2025-H2 | 5 | 1.4 | 3.6× |

A flat enrichment trajectory: the cluster has stabilized rather than growing — in the report "stability", without the word "trend" (3 points are not a trend) [S].

### 2.4 Vendor effect (bearer) [S-demo]

- In K1a one EduStack vendor released 4 of 16 hits (24%).
- Excluding the vendor (post_hoc RR): z drops to 2.9, K1a stops passing confirmation; K1b (2025) holds (3.2, BH fail at the boundary).
- Final wording in the report: "K1's over-representation is confirmed in two cohorts; sensitivity to a single agent is disclosed" — both parts mandatory [F disclaimer 5 + a8-honest].

### 2.5 Testing the client's "school intuition" [S]

Before the audit the client was sure that "generated-text detectors are a red ocean". The data: K2 is locally over-represented (1 cohort), but K4 (the detector–planning link) and K3 are not confirmed. The intuition partially matched the map, partially not — shown to the client as the argument "looking beats feeling" [S].

---

## Layer 3. Extension pass — error and artifact analysis

### 3.1 What could have gone wrong [S]

1. **Vendor monopoly in EduStack:** the top platform generates half the releases. Caught by the bearer flag and the post-hoc robustness without the vendor (§2.4).
2. **Semantic drift of "lesson plan":** before 2023 a template, after — generation. Merging by exact lemma does not distinguish meanings; a risk of underestimating anomality. Noted as a limitation, no compensation [not confirmed].
3. **School-year seasonality:** platform releases pulse toward September; half-year merging smooths partially. Yearly cohort blocks are the main protection [S].
4. **Release duplicates:** one platform ships patch versions as separate fixations. A minor-version filter applied before the freeze (the rule fixed in the RR) [S-demo].
5. **The "free topics" expectation:** the main communication risk of the case — the client expected a menu, received a map. Spelled out at the interview (question 7: "what would make you quit") [S ch01].
6. **Goodhart risk for a PhD student:** choosing a topic by the metric and re-running for a beautiful result — an open contour; the client signed a refusal of iterative optimization [F a7-counter attack 1].

### 3.2 Red team of the case [F a7-counter; application S]

| Attack | Applicability | Patch |
|---|---|---|
| t₀-scan fitting | 2023 is "convenient" for gen-AI | the scan is published; at t₀=2022 the dictionary is 171, K1 is confirmed (z=3.4/3.1) — the verdict is robust [S-demo] |
| Attack №5 | new platforms 2024+ | snapshot of 71 agents; drift 15% [F patch] |
| Bearer fitting | the vendor inflates K1 | flag + robustness without the vendor, both lines in the report [S] |
| Supervisor pressure ("make it prettier") | the co-decision-maker could push | gate decisions are fixed to the client; the supervisor is a report reader, not a co-auditor [S] |

### 3.3 "Not confirmed" items of the case [S-demo]

| # | Statement | Status |
|---|---|---|
| 1 | Completeness of TeachArXiv (deposit policy) | not confirmed |
| 2 | Semantic drift of "lesson plan" | not confirmed, limitation |
| 3 | Closed school/LMS data | outside the frame by definition |
| 4 | Pedagogical value of the confirmed clusters | not measured [F a5-tech] |
| 5 | Stability of vendor disambiguation | not confirmed |

---

## Layer 4. Extension pass — the "what if" variant [S-demo, counterfactual]

### 4.1 What-if A: the client chose express (4 900 ₽ [G] in the RU twin; ≈ $59 [G])

One page without the appendix: K1 and K2 named, no bearer flag or robustness. The PhD student would have left with "detectors are occupied" — and most likely would have chosen "lesson planning" as "free", not knowing about the K1 link. Express for topic choice is the riskiest format: that is exactly where the price of incompleteness is highest [S].

### 4.2 What-if B: a dictionary without subjects (teacher/student dropped)

K1 ("plan × workload") disappears — "teacher-workload analytics" is a subject atom. The verdict shifts toward "not found". Lesson: the subject axis is not garbage in the dictionary; in edtech half of the novelty lives at the intersection "function × subject" [S].

### 4.3 What-if C: t₀ = 2022

Dictionary 171 units; lag zone 2022-H2–2023-H1; the observation window 2024–2025 fully covered. K1: confirmed (z=3.4/3.1), K2: confirmed in 2 cohorts → the verdict would become "occupied, wider" (two clusters instead of a "core"). This shows the sensitivity of the verdict wording to t₀ — which is why the full scan is always published in the report [F a7-counter patch].

### 4.4 What would have changed in price/timeline

Variant C adds +1 day (a doubled robustness window) [G]. A profile-A client usually does not pay for that — which is why the guide (990 ₽ [G №12]) has a mandatory chapter on the t₀-scan: a PhD student must be able to check this themselves [S].

---

## Layer 5. How to show the case to a buyer [S]

### 5.1 Resonance points

- PhD students: "will I repeat someone's dissertation" — the case answers with a table, not with reassurances.
- Academic supervisors: the sources appendix saves hours of arguing "what has been done already".
- Edtech teams: the bearer flag shows who exactly inflates the cluster — that is already reconnaissance, not guessing.

### 5.2 What must not be said

- "We'll tell you which topic is free" — not allowed; only "which segments look unoccupied in open data" [F №16].
- "Your dissertation council will approve" — outside the subject.
- "A guarantee of originality" — a forbidden formulation [F internal legal framework §3].

### Appendix: case mini-FAQ

1. **"What is a bearer flag in plain words?"** Part of the "occupancy" was produced by a single player; this is visible in the report and checkable [S].
2. **"Why isn't K2 a 'full' confirmation?"** Only one cohort — the project reference requires two [F a10-ngram].
3. **"What if the university won't accept this method in a literature review?"** The report is an analytical document with labeling; the dissertation methodology is written by the candidate themselves [S].
4. **"Can you do pre-computer edtech?"** Yes: a dated stream exists (releases, publications since the 2000s), t₀ shifts back [G].
5. **"What if all topics are occupied?"** Then the report will show it — and save years; "nothing unoccupied found" is also a symmetric result [F disclaimer 5].

---

## Appendix A. Full T-card of qualification [V]

```
T1 Dated stream: YES; EduStack (platform releases, second-level dates, 2020–2026)
   + TeachArXiv (preprints 2018–2026); open [V]
T2 Dictionary: extractable; units = function × subject × AI mechanic × context;
   203 units [V]
T3 Agents: platform vendors (registry ids) + preprint authors; the vendor
   monopoly handled by the bearer flag [V]
T4 Population: ~126 post-t₀ fixations, 71 agents; cohorts 28–48 [V]
T5 Chance: hypergeometric + permutation control [V]
T6 Regime: P→R (the generative wave is young; t₀=2023 leaves ~2 years) [G-estimate]
T7 Flags: school-year seasonality; semantic drift of "lesson plan" —
   noted, not compensated [S]
Qualification verdict: AUDIT POSSIBLE (full, P→R regime) [V]
```

## Appendix B. Economics of hours (internal accounting, [S-demo])

| Stage | Hours | Comment |
|---|---|---|
| Interview + brief | 2.0 | removing the "menu of free topics" expectation |
| Qualification | 2.0 | declining the closed school data |
| Freeze + RR | 3.0 | |
| Dictionary | 6.0 | a component cut against slogan-atoms |
| Baseline | 4.0 | the minor-version release filter |
| Run + screen | 2.5 | |
| Checks | 3.5 | bearer robustness without the vendor |
| Report | 8.5 | |
| QA | 2.0 | |
| Total | 33.5 | timeline 6 working days [F project reference 5–7] |

## Appendix C. Vintage and manifest [V]

```
manifest.json:
  source: edustack-releases-20261108.jsonl  sha256 f00d…41a7
  source: teacharxiv-export-20261108.csv    sha256 82c6…19be
  snapshot_id: SNAP-8928
  vintage_date: 2026-11-08
  dictionary_sha256: 1f6e…9a44
  baseline_snapshot_sha256: 3bd9…c07e
  commands.txt: python 3.11.7, cli.py 1.4.2, seed=20261108
```

## Appendix D. Chapter-8 QA checklist [S-demo]

- [x] Summary ↔ body ↔ appendices
- [x] Disclaimers 1–6 verbatim
- [x] grep of forbidden formulations — clean
- [x] K2 honestly marked "local, the ≥2-cohorts criterion not met"
- [x] Bearer 24% + robustness without the vendor — both lines
- [x] "Not confirmed" — 5 items
- [x] Glossary for a non-technical supervisor (p. 12)
- [x] No personal data

## Appendix E. Revision journal

**Revision 1 — the skeptical buyer's eyes [S]:**
1. A PhD student does not read z-tables — a "page for the supervisor" was added: a map in human language with three topic formulations (inside the cluster / at the boundary / periphery).
2. The "menu of topics" expectation was defused weakly — an explicit paragraph "the audit does not issue free topics for 10 years" was added with a reference to brief question 7.
3. The bearer block was strengthened: "one vendor produced a quarter of the hits" — exactly what kept the client from the false conclusion "everyone copies everyone".

**Revision 2 — the honesty editor's eyes [S]:**
1. Labeling check: 4 places with unlabeled numbers fixed.
2. K2: the first version said "confirmed" — corrected to "locally over-represented, criterion not met" [F a10-ngram].
3. Verified there are no promises "the council will approve the topic".
4. Two-axis dating declared before the run and duplicated in the limitations [F disclaimer 4].

## Appendix F. Acceptance mini-dialogue [V]

> **Supervisor:** Why should we trust the map rather than our intuition?
> **Auditor:** Not instead but alongside: the intuition said "detectors are a red ocean", the data confirmed half of it. The map adds dates, hashes and criteria you can re-check.
> **Supervisor:** And the periphery — is it really free?
> **Auditor:** No. The periphery is not confirmed as occupied. The difference is fundamental, and it is spelled out on p. 9.

## Appendix G. Case glossary [S]

- **Slogan-atom** — a field term without component meaning; not included in the dictionary.
- **Vendor monopoly** — the concentration of releases at one platform; the source of the bearer flag.
- **Minor version** — a patch release; filtered before the freeze so fixations are not duplicated.
- **Three topic formulations** — the choice frame: inside the cluster / at the boundary / periphery (periphery ≠ free).

## Appendix H. What this case does NOT prove [S]

1. The freeness of the periphery — deficit was not tested.
2. The pedagogical value of the clusters.
3. That the dissertation council will approve the topic.
4. The stability of "lesson plan" as a unit beyond the window.
5. Legal conclusions about educational solutions — outside the subject.

## Appendix I. Dictionary stop-list and synonym policy [S-demo]

Stop-list (17 universals): ai, education, learning, student, teacher, school, classroom, digital, technology, system, platform, tool, model, study, research, pedagogy, lesson.

Note: "lesson" is in the stop-list, but "lesson-plan generator" is a dictionary unit: the stop-list cuts universals, not target compound terms; the distinction is fixed in the decision journal [S].

Synonym policy:
1. Merging by exact lemma; "AI planning"/"auto-planning" — separate units.
2. Subject forms ("teacher", "educator") — separate units; no synonymization performed (not confirmed).
3. Vendor product names are not units (they would inflate the dictionary's bearer).

Granularity: 4 axes (function × subject × mechanic × context); the subject axis kept against the temptation to simplify — K1 lives on it [S].

## Appendix J. Cross-check with the project reference

| project reference file | What the case took from it |
|---|---|
| NOTES.md (a8-procedure) | the P→R regime, retro-disclosure |
| NOTES.md (a7-counter) | the bearer flag, the Goodhart warning to the client |
| internal reference §1.5 | disclaimers 1–6 |
| internal price list №7 | the full format, 1 revision iteration / 14 days |
| internal rule №16 | the "unoccupied segments" wording |
| auditproduct/methodology ch01 | profile A, question 7 "what would make you quit" |
| internal reference.md | method boundaries for a PhD-student audience |

## Appendix K. Typical objections to this case [S]

1. **"A PhD student doesn't have 9 900 ₽."** — There is the express at 4 900 ₽ [G] (≈ $59 [G]), but for topic choice it is risky (see what-if A); and the guide at 990 ₽ [G №12] for an independent run.
2. **"The supervisor will say this isn't science."** — The report is an analytical document with labeling; the dissertation methodology is written by the candidate, we are not co-authors [S].
3. **"Give us a menu of free topics."** — Not issued and not promised [F BOARD item 4]; we give a map and three types of formulations.
4. **"But K2 passed with z=3.7 — why not confirmed?"** — The ≥2-cohorts criterion [F a10-ngram]; local over-representation is an honest grading, not a dodge.
5. **"What if another dictionary gives a different result?"** — Yes: atomization is an unpatchable DoF [F a8-honest]; the report discloses the dictionary with a hash so this can be checked.

## Appendix L. Portability checklist for a real order [S]

- [ ] Test the "menu of topics" expectation at the interview (question 7), not after
- [ ] Build the dictionary along intersection axes, not disciplinary lists
- [ ] Filter minor release versions before the freeze
- [ ] Prepare the "page for the supervisor" as a separate deliverable
- [ ] Warn in writing about the Goodhart risk of re-runs

## Appendix M. Order chronology [S-demo]

| Date | Event |
|---|---|
| 2026-10-27 | the PhD student's inbound request |
| 2026-10-28 | interview with the supervisor; the "menu of topics" expectation removed |
| 2026-10-29 | offer; 50% prepayment; G1 GO |
| 2026-10-31 | EduStack + TeachArXiv vintage; SNAP-8928 |
| 2026-10-31–11-01 | t₀-scan 2021–2024; RR-2026-edtech-01 |
| 2026-11-01–02 | dictionary of 203 units; minor-version filter |
| 2026-11-03 | baseline: 71 agents; closed school data declined |
| 2026-11-04 | run: 6 candidates |
| 2026-11-05 | checks: BH, placebo 3/200, bearer 24% |
| 2026-11-07–09 | report + "page for the supervisor" |
| 2026-11-09 | QA; revisions; sent |
| 2026-11-16 | acceptance; post-payment; the upsell declined [V] |

## Appendix N. Deliverable package contents [S-demo]

```
deliverable_RR-2026-edtech-01/
  report.pdf                 12 pages                              ✓
  advisor_page.pdf           page for the supervisor               ✓
  topic_frames.pdf           three candidate-topic formulations    ✓
  RR.yaml                    content_hash 7c4a…19e8                ✓
  dictionary.csv + .sha256   203 units                             ✓
  t0_scan.csv                grid 2021–2024                        ✓
  baseline_snapshot.csv      71 agents                             ✓
  manifest.json              QA-verified                           ✓
  commands.txt               versions + seed                       ✓
  STATUS.txt                 STATUS: DONE
```

STATUS: DONE
