# Case C08 — "Digital twins of buildings": novelty audit of a research direction

Package: "Research-direction audit" (`auditproduct/`). File: `cases/c08.md` (RU source) → EN twin `site_en_pack2/en_pages2/c08_en.md`. Case date: 2026-12-17. EN wave 2.

> **CASE DISCLAIMER (mandatory).** Demonstration case: the client, sources, all numbers, hashes and dates are **synthetic** ([S-demo]/[V]). Format of a deliverable, not the result of a real order. The product has zero real paid cases [S, r4]. Coincidences are accidental.

Label legend: [F] = confirmed in-project, [S] = judgement, [G] = hypothesis/assumption, [V] = fictional training fact, [S-demo] = synthetic demonstration number.

---

## Layer 1. First variant of the audit (base run)

### 1.1 Client brief [V]

```
Order: AUD-2026-038 (demo)
Client: a design organization, BIM/digital-twin department (anonymous, 9 people)
Profile: B/V mixed (a group before a grant application + an internal investment)
Format: full audit $119 [G internal price list №7; RU twin 9 900 ₽]; 50% prepayment [F internal price list §3]
Order date: 2026-10-06; start: 2026-10-08
```

- **Client's verbatim request:** "Everyone says 'digital twin of a building', but everyone means something different. We want to apply for R&D in operational twin analytics and understand: has it all been done already, or is it a live field?"
- **Working formulation (agreed):** "Components of digital twins of buildings for the operational stage of the life cycle: over-representation of component combinations against a frozen chance baseline in open post-t₀ fixations."
- **Client decision:** an R&D direction + the novelty section of the application.
- **Dated stream:** the registry of open-source twin tools BuildTwinRegistry [V] (2018–2026) + preprints FacPreprint [V] (2017–2026).
- **Red flags:** the client wanted to "standardize the industry's terminology" in the report — outside the subject (the audit measures fixations, it does not impose an ontology); agreed to remove [S].
- Gates G1.1–G1.4: **GO** [S-demo].

### 1.2 Atom map (dictionary)

Units = components: data layer (BIM/sensorics/events) × analytics (forecast / diagnostics / optimization) × integration (ERP/access control/climate) × context (office / industry / housing) [S-demo]. Dictionary from fixations dated ≤ t₀: **221 units**, min_count=10, max_ngram=3, sha256 `44aa…7c19`. t₀ = 2022 (F2; rationale — the maturity of open BIM stacks; scan 2020–2023).

Top-10 atoms pre-t₀:

| # | Atom | pre-t₀ frequency | Agents | Class |
|---|---|---|---|---|
| 1 | BIM synchronization | 61 | 19 | μ-high |
| 2 | sensor-stream | 52 | 17 | μ-high |
| 3 | energy model | 44 | 14 | μ-high |
| 4 | web 3D visualization | 38 | 12 | μ-high |
| 5 | equipment failure forecast | 29 | 10 | ν-candidate |
| 6 | climate optimization | 25 | 9 | ν-candidate |
| 7 | access-control integration | 20 | 7 | ν-candidate |
| 8 | evacuation scenarios | 16 | 6 | ν-candidate |
| 9 | lease analytics | 13 | 5 | ν-candidate |
| 10 | building digital passport | 11 | 4 | ν-candidate |

K2 guard: μ/ν rank correlation 0.36 → OK [S-demo].

### 1.3 Frozen baseline (RR summary) [V; mechanics F]

```yaml
RR-id: RR-2026-buildtwin-01
status: pre_registered
t0: 2022 (F2); t0-scan: grid 2020–2023, published
lag_zone: [2022-H2, 2023-H1] — excluded
dictionary: 221 units; sha256 44aa…7c19
measures: {mu: co-occurrence, nu: complement-deficit}
params: {m: 3, k: 3, W: 1y, z_screen: 2.5, z_confirm: 3.0, bh_q: 0.05, max_a: 10}
cohorts: BuildTwinRegistry × year; FacPreprint × year; adjacent half-years merged
n_min_hard: 10; n_min_work: 30
placebo: {n: 200, criterion: <= 5%}
baseline_pop: snapshot of 74 agents at t₀; sha256 9d21…f6b0
nu_status: applicable
tooling: cli.py PASS; golden/nu/v1 MATCH [F f15/f21/f33]
```

Cohorts [S-demo]: registry×2023 (n=42), preprints×2023 (n=37), registry×2024 (n=35), preprints×2024 (n=24 — limited power).

### 1.4 Measurement: top anomalous pairs

Screen z≥2.5 → 6 candidates [S-demo]:

```
K1. "equipment failure forecast" × "sensor-stream"      obs=17 exp=5.2  z=3.9  cohorts: registry 2023, preprints 2023
K2. "lease analytics" × "BIM synchronization"           obs=11 exp=3.4  z=3.4  cohort: registry 2024
K3. "climate optimization" × "energy model"             obs=14 exp=5.0  z=3.3  cohort: preprints 2023
K4. "evacuation scenarios" × "access-control integration" obs=9 exp=2.8 z=3.1  cohort: registry 2023
K5. "digital passport" × "lease analytics"              obs=8  exp=2.5  z=3.0  cohort: registry 2024
K6. "access control" × "energy model"                   obs=9  exp=6.8  z=0.9  cohort: preprints 2023
```

After z=3.0 + BH q=0.05:

| # | Pair | Cohorts ok | Enrich | z(max) | Verdict |
|---|---|---|---|---|---|
| K1 | failure×sensorics | 2 | 3.3×/3.0× | 3.9 | **over-represented** |
| K2 | lease×BIM | 1 | 3.2× | 3.4 | not confirmed |
| K3 | climate×energy model | 1 | 2.8× | 3.3 | not confirmed |
| K4 | evacuation×access control | 1 | 3.2× | 3.1 | not confirmed |
| K5 | passport×lease | 1 | 3.2× | 3.0 | not confirmed |
| K6 | access×energy model | — | 1.3× | 0.9 | refuted |

### 1.5 Three artifact checks

1. **Placebo:** 200 pairs → 4 hits (2.0%) ≤ 5% [S-demo] — valid.
2. **Permutation control:** p_perm(K1)=0.003, p_perm(K3)=0.010 — K3 at the boundary and failed BH [S-demo].
3. **Flags:** drift 16% (<20%) — none; bearer 19% in K1 — none (at the boundary, marked as observed); K2 post-t₀ 0.39 — OK. Lag zone clean.

### 1.6 Verdict [S-demo; frame F]

**"PARTIALLY OCCUPIED: one confirmed bundle, the periphery undetermined".** The bundle "equipment failure forecast × sensor-stream" — predictive operational analytics on sensor streams — is over-represented in two cohorts: this is the core one should not enter "as the first" [S]. The other five candidates are not confirmed: the "twins" market in open fixations shows no second established bundle — but deficit was not tested in them either (the test measures over-representation, not emptiness) [S].

For the client: an application worded "we are the first to do predictive operations" will not pass; an application of the K2/K5 class requires a separate freeness check by other means [S]. What is NOT proven: value, feasibility, the field's future. Per project reference №16, the report states which segments look occupied or unoccupied in open data as of the data-vintage date.

### 1.7 What the client received [S-demo]

- A 12-page report with a map of the twin's layers: a dense layer (sensorics + forecast), a middle one (BIM synchronization), an unverified one (passportization, lease).
- A novelty-skeleton formulation for the application: a distancing from the K1 cluster with a list of sources [S].
- Appendices: RR.yaml, dictionary, t0_scan, manifest, commands, baseline_snapshot.
- Upsell white-space 19 900 ₽ [G; EN twin ≈ $249 [G]] — postponed until the grant decision [V].

---

## Layer 2. Extension pass — data detail

### 2.1 Full dictionary map [S-demo]

| Class | Units | Share | Examples |
|---|---|---|---|
| data layers | 56 | 25% | BIM, sensorics, events, documents |
| analytics | 53 | 24% | forecast, diagnostics, optimization, simulation |
| integrations | 49 | 22% | ERP, access control, climate, elevators |
| contexts | 34 | 15% | office, industry, housing, campus |
| visualization | 21 | 10% | web 3D, AR overlays, dashboards |
| other | 8 | 4% | residuals |

Coverage 88% — G4.4 GO. Stop-list: 14 universals ({digital twin, building, model, data…}).

### 2.2 Cohorts [S-demo]

| Cohort | Cells | n | Status |
|---|---|---|---|
| registry×2023 | 4→1 | 42 | OK |
| registry×2024 | 4→1 | 35 | OK |
| preprints×2023 | 4→1 | 37 | OK |
| preprints×2024 | 4→1 | 24 | OK, limited power |
| FM contracts×2023 | — | **6** | **closed**: operators' data are not public [S] |

### 2.3 K1 dynamics by half-years [S-demo]

| Period | obs | exp | enrich |
|---|---|---|---|
| 2023-H2 | 8 | 2.4 | 3.3× |
| 2024-H1 | 6 | 1.9 | 3.2× |
| 2024-H2 | 3 | 1.0 | 3.0× |

A soft weakening — possibly the cluster is ripening into "background"; no interpretation was given (3 points) [S].

### 2.4 The terminological drift of "twin" [S-demo]

- Before 2022 "digital twin of a building" often meant visualization; after — a link with data. Merging by lemma does not distinguish meanings; the dictionary was deliberately built from components (BIM/sensorics/analytics), not from the phrase "digital twin" — this removed the main drift risk [S-decision, documented in the RR].
- Check: the share of fixations with the descriptor phrase "twin" without a component unit = 12% — outside the measurement, noted.

### 2.5 Parameter sensitivity [S-demo]

| Change | K1 |
|---|---|
| min_count 10→8 | yes (3.9→3.7) |
| without preprints (registry only) | yes in the registry, the ≥2-cohorts criterion unachievable — reflected in the report |
| W 1y→2y | yes (3.4× aggregated) |

---

## Layer 3. Extension pass — error and artifact analysis

### 3.1 What could have gone wrong [S]

1. **Slogan-atoms:** "twin", "smart building" — slogans without component load; they would have entered the dictionary and smeared the statistics. Caught by the stop-list and the component-based dictionary design [S].
2. **The FM sector is invisible:** operational contracts and corporate systems are closed — half of the real "occupancy" is outside the frame. Said directly to the client: the open map ≠ the whole map [S].
3. **Release double counting:** a library and its plugins — different agents or one? Rule: plugins are separate agents if the maintainer differs; fixed before the freeze [S-demo].
4. **Vendor linking:** large platforms filter the registry output; a risk of undercounting small tools. Noted in the limitations [not confirmed].
5. **The client's "standardize the industry":** removed at the interview; the audit is not an ontology [S].
6. **Grant-Goodhart:** rewriting the application around the metric and repeated runs — an open contour; the client signed a refusal [F a7-counter].

### 3.2 Red team of the case [F a7-counter; application S]

| Attack | Applicability | Patch |
|---|---|---|
| t₀-scan fitting | t₀=2022 is convenient | the 2020–2023 scan is published; at t₀=2021 K1 is confirmed (z=3.6/3.2) [S-demo] |
| Attack №5 | new tools 2023+ | snapshot of 74 agents; drift 16% [F patch] |
| A dictionary aimed at the answer | "we want a free periphery" | the ≥2-cohorts criterion + BH fixed before the reveal [F a10-ngram] |
| False engineering of the term | "twin" slogans | a component dictionary [S] |

### 3.3 "Not confirmed" items of the case [S-demo]

| # | Statement | Status |
|---|---|---|
| 1 | Occupancy of the FM sector | invisible (cohort closed) |
| 2 | Freeness of the K2/K5 class | not tested (a different test) |
| 3 | Completeness of BuildTwinRegistry | not confirmed |
| 4 | Dynamics after 2024 | outside the vintage |
| 5 | Feasibility of the "holes" for the client | outside the subject |

---

## Layer 4. Extension pass — the "what if" variant [S-demo, counterfactual]

### 4.1 What-if A: the client ordered express (4 900 ₽ [G] in the RU twin; ≈ $59 [G])

One page: K1 named "occupied", K2–K5 not mentioned. The application would have been written "against K1" — correct, but without the map of the unverified periphery the client would have lost 4 axes for the novelty formulation. The full audit paid for itself on one appendix page [S].

### 4.2 What-if B: a dictionary with phrase descriptors ("digital twin" as an atom)

The slogan-atom is over-represented with itself: the "twin × BIM" bundle would give z=5+ — trivial, contentless. A demonstration of the K2 principle: atoms must be system components, not field slogans [F K2; S].

### 4.3 What-if C: t₀ = 2021

Dictionary 194 units; the 2023–2024 window fully covered. K1 is confirmed (z=4.1/3.3); K3 "climate × energy model" is confirmed in 2 cohorts → a verdict of "occupied, two bundles". The main run (t₀=2022) gave a more cautious picture; both variants are in t0_scan, and t₀ was justified before the run, not by the result [F rule].

### 4.4 What would have changed in the client's application

With "two bundles" (variant C), the novelty formulation would also have to distance itself from the climate-energy cluster — the application more honest but narrower. In the main run the client got a wider field of formulations — and that is not "fitting to the client" but a consequence of the fixed t₀ [S].

---

## Layer 5. How to show the case to a buyer [S]

### 5.1 Resonance points

- Design organizations: "we write applications in the dark — here is light with a date and hashes".
- Grant committees: a sources appendix instead of declarations.
- Prop-tech companies: the bearer observation in K1 shows who forms the cluster.

### 5.2 What must not be said

- "We'll tell you whether operational analytics is free" — the test does not measure emptiness; the project reference №16 wording [F].
- "The twin is hype, it will pass" — evaluative judgements outside the subject [S].
- "A guarantee of the grant" — a forbidden formulation [F internal legal framework §3].

### Appendix: case mini-FAQ

1. **"Why weren't 5 pairs confirmed if z reached 3.4?"** One cohort each + BH at 6 candidates [S-demo].
2. **"What is a slogan-atom?"** A field term without component meaning; not included in the dictionary — otherwise the statistics measure fashion, not structure [S].
3. **"Why was FM closed but preprints×2024 with n=24 kept?"** FM data are closed on principle (no open stream); preprints are open but small — the difference between "no source" and "weak power" [S].
4. **"Is this a real client?"** No — a demo; all names are fictional [V].
5. **"Will you help with the application itself?"** No — co-authorship is outside the subject; the formulation skeleton with sources — yes [S ch01].

---

## Appendix A. Full T-card of qualification [V]

```
T1 Dated stream: YES; BuildTwinRegistry (open-source twin tools,
   2018–2026) + FacPreprint (preprints 2017–2026); open [V]
T2 Dictionary: extractable; units = data layer × analytics × integration ×
   context; 221 units [V]
T3 Agents: maintainers + authors; the rule "a plugin = a separate agent at a
   different maintainer" fixed before the freeze [V]
T4 Population: ~101 post-t₀ fixations, 74 agents; cohorts 24–42 [V]
T5 Chance: hypergeometric + permutation control [V]
T6 Regime: P→R [G-estimate]
T7 Flags: the terminological drift of "twin" (solved by a component
   dictionary); the FM sector invisible [S]
Qualification verdict: AUDIT POSSIBLE (full, P→R regime) [V]
```

## Appendix B. Economics of hours (internal accounting, [S-demo])

| Stage | Hours | Comment |
|---|---|---|
| Interview + brief | 2.0 | removing the "standardize the industry" request |
| Qualification | 2.5 | |
| Freeze + RR | 3.0 | |
| Dictionary | 6.5 | a component cut against slogans |
| Baseline | 4.5 | the plugin rule documented |
| Run + screen | 2.5 | |
| Checks | 3.5 | bearer 19% at the boundary — marked as observed |
| Report | 8.0 | |
| QA | 2.0 | |
| Total | 34.5 | timeline 6 working days [F project reference 5–7] |

## Appendix C. Vintage and manifest [V]

```
manifest.json:
  source: buildtwinregistry-dump-20261012.tar.gz  sha256 44d8…e0c7
  source: facpreprint-export-20261012.csv         sha256 9b52…36af
  snapshot_id: SNAP-8855
  vintage_date: 2026-10-12
  dictionary_sha256: 44aa…7c19
  baseline_snapshot_sha256: 9d21…f6b0
  commands.txt: python 3.11.7, cli.py 1.4.2, seed=20261012
```

## Appendix D. Chapter-8 QA checklist [S-demo]

- [x] Summary ↔ body ↔ appendices
- [x] Disclaimers 1–6 verbatim
- [x] grep of forbidden formulations — clean
- [x] The slogan-atom "twin" absent from the dictionary (checked by searching dictionary.csv)
- [x] The FM cohort: closed with an explanation, not deleted
- [x] K1 with its soft weakening — numbers without interpretation
- [x] "Not confirmed" — 5 items
- [x] No personal data

## Appendix E. Revision journal

**Revision 1 — the skeptical buyer's eyes [S]:**
1. The client asked "for the grant" — a novelty-formulation skeleton with a list of distancing sources from K1 was added; without it the report would have been "about science", not about their application.
2. The terminological drift of "twin" was moved into a separate inset — the first question of any industry skeptic.
3. Removed "the field is young, you'll make it" — a temporal assessment outside the data.

**Revision 2 — the honesty editor's eyes [S]:**
1. Labeling: 3 places fixed.
2. Checked that "partially occupied" did not turn into "almost free" in any paragraph.
3. Cross-check with project reference №16 and disclaimer 2: zero legal formulations.
4. The FM limitation duplicated in the summary — so that reading only page 1 does not produce a false conclusion.

## Appendix F. Acceptance mini-dialogue [V]

> **Client:** You have one confirmed pair. Is that little?
> **Auditor:** That is normal: one of six candidates passed all thresholds — plus five borderline ones with numbers. If all six had confirmed, I would suspect the dictionary of fitting.
> **Client:** And the FM companies?
> **Auditor:** Invisible: their data are closed. That is a report limitation, not field silence — written on p. 4 and duplicated in the summary.

## Appendix G. Case glossary [S]

- **Slogan-atom** — a term without component load ("smart building").
- **Plugin-agent** — an extension with a different maintainer; a separate agent by the freeze rule.
- **FM sector** — facility-management operators; their data are closed.
- **Pioneer layer** — the first bundles forming a cluster (K1).

## Appendix H. What this case does NOT prove [S]

1. The freeness of lease analytics and passportization — not tested.
2. The occupancy of the FM sector — invisible.
3. The value of predictive analytics.
4. The success of the grant application.
5. Terminology standardization — outside the subject.

## Appendix I. Dictionary stop-list and synonym policy [S-demo]

Stop-list (14 universals): digital, twin, building, bim, smart, facility, model, data, system, platform, iot, cloud, integration, solution.

Note: "BIM synchronization" remains a unit — "BIM" is componential, not a slogan; the component/slogan distinction was done manually over the top-40 candidates with a journal [S].

Synonym policy:
1. "Digital twin" is NOT a unit (a slogan-atom); the units are layer components.
2. "Access control system (СКУД)"/"access control" — merged as abbreviation ↔ expansion in one context.
3. Vendor and proprietary-stack names are not units.

Granularity: 5 classes; the "context" axis (office/industry/housing) kept — it lets the client tie the map to their object portfolio [S].

## Appendix J. Cross-check with the project reference

| project reference file | What the case took from it |
|---|---|
| NOTES.md (a8-procedure) | the P→R regime |
| NOTES.md (a7-counter) | attack №5, bearer, t₀-scan |
| NOTES.md (a8-honest) | the unpatchable atomization DoF — disclosed |
| internal reference §1.5 | disclaimers 1–6 |
| internal rule №16 | the verdict wording |
| internal price list №7 | the full format, a revision iteration |
| auditproduct/methodology ch03 | the freeze and pre-registration |

## Appendix K. Typical objections to this case [S]

1. **"'Digital twin' is a fashion term; how did you measure without it?"** — Precisely because of that: a slogan in the dictionary makes the statistics a reflection of fashion; components measure structure. Explained in the inset on p. 5.
2. **"One pair out of six is weak."** — The norm for an honest run; "all six" would be a red flag [S sample_report, lesson 2].
3. **"The FM sector is half the market, and you don't see it."** — True, and it is written in the summary, not hidden: the open map ≠ the whole map [S].
4. **"Help us write the whole application."** — Co-authorship is outside the subject; the formulation skeleton with sources — yes [S ch01].
5. **"Why wasn't climate-energy confirmed, it's obvious?"** — "Obvious" means a frequent pre-t₀ bundle (background); the test confirms fresh bundles, and K3 failed the two-cohort criterion.

## Appendix L. Portability checklist for a real order [S]

- [ ] Separate slogan-atoms from components before the freeze (a decision journal)
- [ ] Fix the rule "is a plugin an agent?" before the reveal
- [ ] Duplicate the main limitations in the summary (not only in §limitations)
- [ ] Prepare the novelty skeleton for the application from day one
- [ ] Do not mix descriptor observations with tests in one table

## Appendix M. Order chronology [S-demo]

| Date | Event |
|---|---|
| 2026-10-06 | inbound request; the "standardize the industry" request removed |
| 2026-10-07 | interview; agreement on the subject; 50% prepayment |
| 2026-10-09 | BuildTwinRegistry + FacPreprint vintage; SNAP-8855 |
| 2026-10-09–10 | t₀-scan 2020–2023; RR-2026-buildtwin-01 |
| 2026-10-10–12 | dictionary of 221 units; slogan-atom screening |
| 2026-10-13 | baseline: 74 agents; the plugin rule fixed |
| 2026-10-14 | run: 6 candidates |
| 2026-10-15 | checks: BH, placebo 4/200, bearer 19% observed |
| 2026-10-17–20 | report + the novelty skeleton for the application |
| 2026-10-20 | QA; revisions; sent |
| 2026-10-27 | acceptance; 50% post-payment; the upsell postponed [V] |

## Appendix N. Deliverable package contents [S-demo]

```
deliverable_RR-2026-buildtwin-01/
  report.pdf                 12 pages                              ✓
  grant_skeleton.pdf         the novelty skeleton for the application ✓
  RR.yaml                    content_hash f2a9…60c1                ✓
  dictionary.csv + .sha256   221 units                             ✓
  t0_scan.csv                grid 2020–2023                        ✓
  baseline_snapshot.csv      74 agents                             ✓
  manifest.json              QA-verified                           ✓
  commands.txt               versions + seed                       ✓
  STATUS.txt                 STATUS: DONE
```

STATUS: DONE
