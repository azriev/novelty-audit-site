# Case C07 — "Agri-drones": novelty audit of a research direction

Package: "Research-direction audit" (`auditproduct/`). File: `cases/c07.md` (RU source) → EN twin `site_en_pack2/en_pages2/c07_en.md`. Case date: 2026-12-17. EN wave 2.

> **CASE DISCLAIMER (mandatory).** Demonstration case: the client, sources, all numbers, hashes and dates are **synthetic** ([S-demo]/[V]). Format of a deliverable, not the result of a real order. The product has zero real paid cases [S, r4]. Coincidences are accidental.

Label legend: [F] = confirmed in-project, [S] = judgement, [G] = hypothesis/assumption, [V] = fictional training fact, [S-demo] = synthetic demonstration number.

---

## Layer 1. First variant of the audit (base run)

### 1.1 Client brief [V]

```
Order: AUD-2026-035 (demo)
Client: an agrotech integrator, 15 people (anonymous)
Profile: V (a team before an internal investment + a subsidy application)
Format: full audit $119 [G internal price list №7; RU twin 9 900 ₽]; 50% prepayment [F internal price list §3]
Order date: 2026-09-29; start: 2026-10-01
```

- **Client's verbatim request:** "We've been building spraying drones for 5 years. The board says: the market is over-heated, drones are everywhere already. We need to understand: where the field is already dense, and whether there are cells we can still make in time."
- **Working formulation (agreed):** "Multi-rotor agri-drones for crop-protection application and phytosanitary monitoring: over-representation of component combinations against a frozen chance baseline in patent publications and open-source fixations post-t₀."
- **Client decision:** an investment into one of three directions (spraying / monitoring / seed logistics).
- **Dated stream:** the open feed of patent publications AgriPatFeed [V] (2013–2026) + the registry of open-source flight stacks AgroDroneHub [V] (2016–2026).
- **Red flags:** the client asked to "confirm our patent is strong" — a legal conclusion, refused in that part, reformulated [F internal legal framework §0].
- Gates G1.1–G1.4: **GO** [S-demo].

### 1.2 Atom map (dictionary)

Units = components: function (application / monitoring / logistics) × platform (multi-rotor / fixed-wing / hybrid) × sensorics × autopilot mechanics × agro-context (crop / phase). Dictionary from fixations dated ≤ t₀: **259 units**, min_count=10, max_ngram=3, sha256 `e93b…2c58`. t₀ = 2020 (F2; rationale — the start of mass certified application; scan 2018–2021).

Top-10 atoms pre-t₀:

| # | Atom | pre-t₀ frequency | Agents | Class |
|---|---|---|---|---|
| 1 | application rate per map | 78 | 26 | μ-high |
| 2 | spraying-multi-rotor | 66 | 22 | μ-high |
| 3 | NDVI monitoring | 59 | 20 | μ-high |
| 4 | variable-volume tank module | 44 | 15 | μ-high |
| 5 | droplet-drift model | 31 | 11 | ν-candidate |
| 6 | swarm coordination | 27 | 9 | ν-candidate |
| 7 | charged nozzles | 23 | 8 | ν-candidate |
| 8 | seed-capsule logistics | 18 | 6 | ν-candidate |
| 9 | late-blight detector | 15 | 5 | ν-candidate |
| 10 | landing on farmland | 11 | 4 | ν-candidate |

K2 guard: μ/ν rank correlation 0.31 → OK [S-demo].

### 1.3 Frozen baseline (RR summary) [V; mechanics F]

```yaml
RR-id: RR-2026-agrodrone-01
status: pre_registered
t0: 2020 (F2); t0-scan: grid 2018–2021, published
lag_zone: [2020-H2, 2021-H1] — excluded
dictionary: 259 units; sha256 e93b…2c58
measures: {mu: co-occurrence, nu: complement-deficit}
params: {m: 3, k: 3, W: 1y, z_screen: 2.5, z_confirm: 3.0, bh_q: 0.05, max_a: 10}
cohorts: AgriPatFeed × year; AgroDroneHub × year; adjacent half-years merged
n_min_hard: 10; n_min_work: 30
placebo: {n: 200, criterion: <= 5%}
baseline_pop: snapshot of 97 agents at t₀; sha256 51f0…aa38
nu_status: applicable
tooling: cli.py PASS; golden/nu/v1 MATCH [F f15/f21/f33]
```

Cohorts [S-demo]: patents×2021 (n=71), patents×2022 (n=64), repositories×2021–2022 (merged, n=28), patents×2023 (n=52).

### 1.4 Measurement: top anomalous pairs

Screen z≥2.5 → 9 candidates [S-demo]:

```
K1. "droplet-drift model" × "application rate per map"   obs=27 exp=7.2  z=4.8  cohorts: patents 2021, 2022
K2. "swarm coordination" × "spraying-multi-rotor"        obs=21 exp=5.8  z=4.3  cohorts: patents 2022, repositories
K3. "charged nozzles" × "tank module"                    obs=18 exp=5.1  z=4.0  cohort: patents 2021
K4. "late-blight detector" × "NDVI monitoring"           obs=16 exp=4.7  z=3.7  cohort: patents 2022
K5. "farmland landing" × "swarm coordination"            obs=10 exp=2.9  z=3.4  cohort: repositories
K6. "seed logistics" × "NDVI monitoring"                 obs=13 exp=4.2  z=3.4  cohort: patents 2023
K7. "drift model" × "charged nozzles"                    obs=12 exp=3.8  z=3.2  cohort: patents 2021
K8. "landing" × "tank module"                            obs=8  exp=2.4  z=3.0  cohort: repositories
K9. "late-blight detector" × "drift model"               obs=9  exp=7.1  z=0.8  cohort: patents 2022
```

After z=3.0 + BH q=0.05 (9 candidates):

| # | Pair | Cohorts ok | Enrich | z(max) | Verdict |
|---|---|---|---|---|---|
| K1 | drift×rate | 2 | 3.8×/3.5× | 4.8 | **over-represented** |
| K2 | swarm×spraying | 2 | 3.6×/3.4× | 4.3 | **over-represented** |
| K3 | nozzles×tank | 1 | 3.5× | 4.0 | not confirmed |
| K4 | blight×NDVI | 1 | 3.4× | 3.7 | not confirmed |
| K5 | landing×swarm | 1 | 3.4× | 3.4 | not confirmed |
| K6 | seeds×NDVI | 1 | 3.1× | 3.4 | not confirmed |
| K7 | drift×nozzles | 1 | 3.2× | 3.2 | not confirmed |
| K8 | landing×tank | 1 | 3.3× | 3.0 | not confirmed |
| K9 | blight×drift | — | 1.3× | 0.8 | refuted |

### 1.5 Three artifact checks

1. **Placebo:** 200 pairs → 5 hits (2.5%) ≤ 5% [S-demo] — valid.
2. **Permutation control:** p_perm(K1)=0.001, p_perm(K2)=0.003 — consistent [S-demo].
3. **Flags:** drift 8% — none; bearer: K1 — max single-applicant share 17% — none; K2 — 26% (one open swarm-firmware ecosystem) — **bearer flag set**; K2 post-t₀ 0.34 — OK. Lag zone clean.

### 1.6 Verdict [S-demo; frame F]

**"TOPIC OCCUPIED" — the application core is confirmed by two independent bundles.** (1) "droplet-drift model × application rate per map" and (2) "swarm coordination × spraying" are each over-represented in two cohorts. Precision application with drift accounting and swarm coordination are already standard clusters of patent and open-source repertoires [S].

For the client's decision: the "spraying" direction is dense on both axes (sensorics + coordination); "monitoring" is partially dense (K4 in one cohort); "seed logistics" — confirmed neither in occupancy nor in deficit (K5/K6/K8 one cohort each) [S]. The audit does not choose the direction for the client [F №16].

### 1.7 What the client received [S-demo]

- A 12-page report: a map of the three directions, the table of 9 candidates (including the 7 failures — with numbers), a bearer note on K2.
- 4 "hole" formulations with the "why the hole may be an artifact" block: closed corporate firmware, the patent publication lag (18 months), regional unevenness of filings.
- Appendices: RR.yaml, dictionary, t0_scan, manifest, commands, baseline_snapshot.
- Upsell white-space 19 900 ₽ [G; EN twin ≈ $249 [G]] — **converted**: a separate report on the "seed logistics" class (the client chose that direction and ordered a deep scan) [V].

---

## Layer 2. Extension pass — data detail

### 2.1 Full dictionary map [S-demo]

| Class | Units | Share | Examples |
|---|---|---|---|
| functions | 63 | 24% | application, monitoring, logistics |
| platforms | 41 | 16% | multi-rotor, fixed-wing, hybrid VTOL |
| sensorics | 58 | 22% | NDVI, multispectral, lidar height |
| autopilot mechanics | 47 | 18% | swarm coordination, route planner, RTK precision |
| agro-contexts | 34 | 13% | crop, phase, zone map |
| other | 16 | 6% | residuals |

Coverage 93% — G4.4 GO. Stop-list: 16 universals ({drone, uav, spray, field…}).

### 2.2 Cohorts [S-demo]

| Cohort | Cells | n | Status |
|---|---|---|---|
| patents×2021 | 4→1 | 71 | OK |
| patents×2022 | 4→1 | 64 | OK |
| patents×2023 | 4→1 | 52 | OK |
| repositories×2021–2022 | 8→2 | 28 | OK, limited power |
| certification dossiers×2022 | — | **3** | **closed at qualification**: dossiers are not public [F internal legal framework §3] |

### 2.3 K1 and K2 dynamics by half-years [S-demo]

| Period | K1 obs/exp (enrich) | K2 obs/exp (enrich) |
|---|---|---|
| 2021-H2 | 11/2.9 (3.8×) | 8/2.2 (3.6×) |
| 2022-H1 | 9/2.5 (3.6×) | 7/2.1 (3.3×) |
| 2022-H2 | 7/2.0 (3.5×) | 6/1.9 (3.2×) |

Both bundles are stable across three windows; neither growth nor decline was claimed [S].

### 2.4 The patent publication lag [S-demo]

- AgriPatFeed publishes an application 18 months after filing [V] → a fixation is "dated by publication", not by the filing decision.
- Consequence: for the last 1.5 years competitors "have already filed but are not yet visible". This is a structural limit of any patent carrier; a mandatory page in the report [S].

### 2.5 Regional structure of filings [S-demo]

| Region (per the feed) | Share of fixations 2021–2023 |
|---|---|
| East Asia | 41% |
| North America | 26% |
| Europe | 19% |
| others | 14% |

The regional skew is noted as a generalization limitation: the density map describes the global stream, not the client's local market [S].

---

## Layer 3. Extension pass — error and artifact analysis

### 3.1 What could have gone wrong [S]

1. **Patent families:** one technology = filings in 3–5 jurisdictions. Families merged by priority before the freeze; without it K1 would be inflated twofold [S-demo].
2. **The certification barrier:** in the client's jurisdiction, crop-protection application requires a dossier — zero open data, the cohort closed. The client understands that "regulatory silence" ≠ "the field is free" [S].
3. **The firmware bearer:** the open swarm ecosystem produced 26% of K2's hits — a genuine single player. The flag is set; robustness without it checked (K2 z=3.2 — holds in one cohort, falls from "two cohorts" to "one") [S-demo].
4. **NDVI universality:** the atom enters half the repertoires — μ-high; bundles with it are easily "confirmed" by background frequency. Control: K4 failed BH, and that is the correct behavior of the thresholds [S].
5. **The client's patent illusions:** "our patent is strong" — the assessment refused; an attorney suggested [F internal legal framework].
6. **The subsidy deadline:** time pressure could push toward skipping gates; a calendar with a +1-day buffer for a BLOCKED analysis [S ch01 §1.10 p.6].

### 3.2 Red team of the case [F a7-counter; application S]

| Attack | Applicability | Patch |
|---|---|---|
| t₀-scan fitting | t₀=2020 suits the client | the 2018–2021 scan is published; at t₀=2019 K1/K2 are confirmed too [S-demo] |
| Attack №5 | new applicants 2021+ | snapshot of 97 agents; drift 8% [F patch] |
| Family inflation | jurisdiction duplicates | family merging before the freeze [S] |
| "Sell a verdict on the direction" | board pressure | a map without a decision; the project reference №16 wording [F] |

### 3.3 "Not confirmed" items of the case [S-demo]

| # | Statement | Status |
|---|---|---|
| 1 | Occupancy of certified solutions | invisible (dossiers closed) |
| 2 | The client's local (regional) market | the map is a global stream |
| 3 | Patents filed after the 2024 lag | outside the vintage |
| 4 | Technical feasibility of the "holes" | outside the subject [F README §6] |
| 5 | The stability of family merging | not confirmed |

---

## Layer 4. Extension pass — the "what if" variant [S-demo, counterfactual]

### 4.1 What-if A: the client ordered a white-label scan (4 900 ₽ [G] in the RU twin; ≈ $59 [G])

A frequency top without a baseline: "application rate" and "NDVI" — the conclusion "everything was occupied long ago" and a refusal of all three directions. The full audit showed: NDVI bundles do not pass confirmation (K4, K6) — an "over-heated descriptor", not an occupied cell. A difference of formats = a difference of decisions [S].

### 4.2 What-if B: a dictionary without autopilot mechanics

K2 ("swarm × spraying") disappears. Verdict: "occupied, one bundle". A client choosing between application and logistics would lose the main argument against the "swarm" direction — or, conversely, a false argument for it [S]. Lesson: do not cut the dictionary along the team's competencies — blind spots become decisions [S].

### 4.3 What-if C: t₀ = 2018

Dictionary 214 units; a 4-year window. K1/K2 confirmed; K5 ("landing × swarm") confirmed in 2 cohorts — a verdict of "occupied, three bundles". The earlier the t₀, the more bundles the field has had time to show — the method is conservative in favor of "occupied", which the report states honestly [S-demo].

### 4.4 What would have changed in the client's decision

With "three bundles" (variant C), seed logistics would look denser, and the client might not have ordered the white-space on it. The main run (t₀=2020) left K5 unconfirmed — and the client bought the scan exactly there. Both decisions are legitimate; the audit does not pick t₀ to fit the desired decision [F t₀ freeze rule].

---

## Layer 5. How to show the case to a buyer [S]

### 5.1 Resonance points

- Agrotech integrators: "the board says 'over-heated' — show them a table instead of an argument".
- Subsidy applications: a sources appendix for the direction justification.
- Bureaus: the case demonstrates work with patent families and the publication lag — a competency "keyword scanners" do not have [S].

### 5.2 What must not be said

- "Your patent is strong/weak" — a legal conclusion, forbidden [F internal legal framework §0].
- "Seed logistics is free" — not confirmed in occupancy nor in deficit; only "not over-represented in the open window" [S].
- "A guarantee of a subsidy/market" — outside the subject, a forbidden formulation [F internal legal framework §3].

### Appendix: case mini-FAQ

1. **"Why t₀=2020 and not 2023?"** The F2 rationale was fixed before the run; the full 2018–2021 scan is attached, and it shows the choice was not "convenient" [S-demo].
2. **"What does patent-family merging mean?"** One technology in 5 jurisdictions is one agent-fact, not five; otherwise the statistics are inflated [S].
3. **"Why isn't the swarm firmware 'the whole industry'?"** That is the open part; corporate firmware is invisible — limitation №1, §3.3.
4. **"Can competitors be checked the same way by region?"** A separate RR with a regional cohort axis — possible if open data allow [G].
5. **"What is returned if the audit fails?"** The prepayment for a failed report is returned/carried over [G internal price list §1].

---

## Appendix A. Full T-card of qualification [V]

```
T1 Dated stream: YES; AgriPatFeed (patent publications, filing dates,
   2013–2026) + AgroDroneHub (open-source flight stacks 2016–2026); open [V]
T2 Dictionary: extractable; units = function × platform × sensorics ×
   autopilot × agro-context; 259 units [V]
T3 Agents: applicants (patent families merged before the freeze) +
   firmware maintainers [V]
T4 Population: ~187 post-t₀ fixations, 97 agents; cohorts 28–71 [V]
T5 Chance: hypergeometric + permutation control [V]
T6 Regime: R-type (a mature field, a 3-year window) [G-estimate]
T7 Flags: the patent publication lag of 18 months; certification dossiers
   closed; a regional skew of the stream [S]
Qualification verdict: AUDIT POSSIBLE (full) [V]
```

## Appendix B. Economics of hours (internal accounting, [S-demo])

| Stage | Hours | Comment |
|---|---|---|
| Interview + brief | 2.5 | the refusal of "patent assessment" + referral |
| Qualification | 2.5 | |
| Freeze + RR | 3.0 | |
| Dictionary | 8.0 | 5 axes, the portfolio's largest dictionary |
| Baseline + family merging | 6.0 | |
| Run + screen | 3.5 | 9 candidates |
| Checks | 4.5 | bearer K2 + robustness |
| Report | 9.0 | |
| QA | 2.5 | |
| Total | 41.5 | timeline 7 working days [F project reference 5–7]; the upsell — a separate order |

## Appendix C. Vintage and manifest [V]

```
manifest.json:
  source: agripatfeed-export-20261004.csv   sha256 90c3…d7f2
  source: agrodronehub-dump-20261004.tar.gz sha256 25e8…4c19
  snapshot_id: SNAP-8842
  vintage_date: 2026-10-04
  dictionary_sha256: e93b…2c58
  baseline_snapshot_sha256: 51f0…aa38
  commands.txt: python 3.11.7, cli.py 1.4.2, seed=20261004
```

## Appendix D. Chapter-8 QA checklist [S-demo]

- [x] Summary ↔ body ↔ appendices
- [x] Disclaimers 1–6 verbatim
- [x] grep of forbidden formulations — clean
- [x] Zero patentability assessments (checked by searching "strong patent", "cleanliness")
- [x] The 18-month patent lag — a separate page
- [x] Bearer 26% of K2 + robustness without the firmware ecosystem
- [x] The regional limitation — in the summary
- [x] "Not confirmed" — 5 items
- [x] No personal data

## Appendix E. Revision journal

**Revision 1 — the skeptical buyer's eyes [S]:**
1. The client's board argued with the words "over-heated / not over-heated" — a one-page summary "three directions in three lines" was added with density levels (confirmed / local / undetermined).
2. Patent-family merging was not mentioned at first — added: without it K1 would look twice as strong, and a skeptic would find that first.
3. The wording "you can still make it in time" was removed from the client letter — temporal pressure outside the data.

**Revision 2 — the honesty editor's eyes [S]:**
1. Labeling: 4 places fixed.
2. "Seed logistics is free" → "seed logistics: over-representation not confirmed" — cross-checked with project reference №16.
3. Verified: t₀=2020 was justified in the brief by the regulatory wave, before the run; the scan attached.
4. Verified the word "guarantee" appears only in forbidden lists.

## Appendix F. Acceptance mini-dialogue [V]

> **Client:** So we shouldn't go into spraying?
> **Auditor:** The decision is yours. The data say: both spraying bundles are over-represented in two cohorts. That is the density of open fixations, not a ban on the direction.
> **Client:** And seed logistics?
> **Auditor:** Not confirmed as occupied and not confirmed as free — which is exactly why you ordered a separate deep scan on it.

## Appendix G. Case glossary [S]

- **Droplet-drift model** — a forecast of droplet drift during application; the K1 axis.
- **Patent publication lag** — 18 months from filing to publication [V]; a structural limit of the patent carrier.
- **Filings family** — one technology in several jurisdictions.
- **Certification dossier** — a closed regulatory document; the cohort closed at qualification.

## Appendix H. What this case does NOT prove [S]

1. The freeness of seed logistics — not tested.
2. The strength/cleanliness of the client's patent — see an attorney [F].
3. The client's local market — the map is a global stream.
4. The technical feasibility of the "holes".
5. The success of the subsidy application.

## Appendix I. Dictionary stop-list and synonym policy [S-demo]

Stop-list (16 universals): drone, uav, spray, spraying, field, crop, agriculture, farming, system, platform, autonomous, flight, battery, payload, control, data.

Synonym policy:
1. "Spraying"/"crop-protection application" — separate units (different regulatory regimes); the merging rejected by the decision journal.
2. "NDVI" and "vegetation index" — merged as an exact lemma ↔ an established abbreviation in one context; the decision is in the journal.
3. Platform manufacturer names are not units.

Granularity: 5 axes — the portfolio's largest dictionary (259 units); the fifth axis (agro-context: crop/phase) is what distinguishes agri-specifics from general robotics [S].

## Appendix J. Cross-check with the project reference

| project reference file | What the case took from it |
|---|---|
| NOTES.md (a8-procedure) | the 5-step procedure, R regime |
| NOTES.md (a7-counter) | attack №5, t₀-scan, bearer |
| internal reference §1.3–1.4 | candidate tables, the "holes" formulation |
| internal reference §1.5 | disclaimers 1–6 |
| internal legal framework §0 | the refusal of a patent assessment, referral |
| internal rule №16 | a map without a decision for the client |
| internal price list №9 | the white-space upsell [G] |

## Appendix K. Typical objections to this case [S]

1. **"The 18-month patent lag devalues your analysis."** — It limits freshness, not mechanics: the report says directly that the last 1.5 years of filings are invisible; it is a mandatory-reading page.
2. **"The swarm firmware is one vendor, so K2 is fictitious."** — It would be fictitious without the check: robustness without the ecosystem is shown, K2 holds in one cohort — recorded in both lines.
3. **"Agri is a regional business; your global map is useless."** — For the local market — yes, a limitation; for choosing a technology direction — a working tool [S].
4. **"Make it cheaper; competitors charge 5 000 ₽."** — Competitors sell a list; we sell a freeze, hashes and gates — a price-per-page comparison is incorrect [S ch01].
5. **"Why t₀=2020 and not 2023?"** — The F2 rationale (the certification wave) was fixed before the run; the 2018–2021 scan is attached and shows the choice was not convenient.

## Appendix L. Portability checklist for a real order [S]

- [ ] Merge patent families before the freeze (otherwise inflation ×2–5)
- [ ] Always run the pre-census accounting for the publication lag
- [ ] Keep all dictionary axes, including "quiet" ones — they feed the upsell
- [ ] Prepare the one-pager for the board and for the subsidy application separately
- [ ] Patent questions — referral to an attorney only [F internal legal framework]

## Appendix M. Order chronology [S-demo]

| Date | Event |
|---|---|
| 2026-09-29 | inbound request; the refusal of "patent assessment" |
| 2026-09-30 | interview; agreement on the subject; 50% prepayment |
| 2026-10-02 | AgriPatFeed + AgroDroneHub vintage; SNAP-8842 |
| 2026-10-02–05 | t₀-scan 2018–2021; RR-2026-agrodrone-01 |
| 2026-10-05–08 | dictionary of 259 units; patent-family merging |
| 2026-10-08 | baseline: 97 agents; cohorts |
| 2026-10-09 | run: 9 candidates |
| 2026-10-12 | checks: BH, placebo 5/200, bearer 26% of K2 |
| 2026-10-14–17 | the 12-page report + the three-directions one-pager |
| 2026-10-17 | QA; revisions; sent |
| 2026-10-24 | acceptance; 50% post-payment |
| 2026-10-27 | the white-space upsell "seed logistics" — start [V] |

## Appendix N. Deliverable package contents [S-demo]

```
deliverable_RR-2026-agrodrone-01/
  report.pdf                      12 pages                        ✓
  directions_summary.pdf          3 directions in 3 lines         ✓
  RR.yaml                         content_hash 6e08…b1d4          ✓
  dictionary.csv + .sha256        259 units                       ✓
  t0_scan.csv                     grid 2018–2021                  ✓
  baseline_snapshot.csv           97 agents                       ✓
  patent_family_log.txt           the family-merging journal      ✓
  manifest.json                   QA-verified                     ✓
  commands.txt                    versions + seed                 ✓
  STATUS.txt                      STATUS: DONE
```

STATUS: DONE
