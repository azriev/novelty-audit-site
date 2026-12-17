# Case C05 — "Quantum algorithms for finance": novelty audit of a research direction

Package: "Research-direction audit" (`auditproduct/`). File: `cases/c05.md` (RU source) → EN twin `site_en_pack2/en_pages2/c05_en.md`. Case date: 2026-12-17. EN wave 2.

> **CASE DISCLAIMER (mandatory).** Demonstration case: the client, sources, all numbers, hashes and dates are **synthetic** ([S-demo]/[V]). Format of a deliverable, not the result of a real order. The product has zero real paid cases [S, r4]. Coincidences are accidental.

Label legend: [F] = confirmed in-project, [S] = judgement, [G] = hypothesis/assumption, [V] = fictional training fact, [S-demo] = synthetic demonstration number.

---

## Layer 1. First variant of the audit (base run)

### 1.1 Client brief [V]

```
Order: AUD-2026-031 (demo)
Client: quantum research group of a financial organization (anonymous, 6 people)
Profile: V (an R&D team before an internal 3-year mandate)
Format: full audit $119 [G internal price list №7; RU twin 9 900 ₽]; 50% prepayment [F internal price list §3]
Order date: 2026-10-13; start: 2026-10-15
```

- **Client's verbatim request:** "The board asks: quantum portfolio optimization — are we already late, or is the window open? We want numbers, not consultants' consensus opinions."
- **Working formulation (agreed):** "Quantum and quantum-hybrid algorithms for financial optimization (portfolios, risk, hedging): over-representation of component combinations against a frozen chance baseline in open post-t₀ fixations."
- **Client decision:** an internal mandate (a 3-year budget) + the choice of a sub-direction.
- **Dated stream:** preprint index QuantFinLedger [V] (2016–2026) + feed of open-source repositories QuSwapFeed [V] (2018–2026).
- **Red flags:** the client asked to "assess when the quantum computer catches up" — outside the subject (no technology forecasts are issued) [F BOARD item 4]; removed in writing.
- Gates G1.1–G1.4: **GO** [S-demo].

### 1.2 Atom map (dictionary)

Units = components: problem (optimization / risk / pricing) × quantum mechanic (QAOA / variational / annealing / sampling) × hybrid wrapping (pre-processing / decoding / validation) × financial context [S-demo]. Dictionary from fixations dated ≤ t₀: **236 units**, min_count=10, max_ngram=3, sha256 `b2ce…40af`. t₀ = 2021 (F2; rationale — the start of corporate quantum programs; scan 2019–2022).

Top-10 atoms pre-t₀:

| # | Atom | pre-t₀ frequency | Agents | Class |
|---|---|---|---|---|
| 1 | QAOA portfolio | 66 | 21 | μ-high |
| 2 | variational solver | 58 | 19 | μ-high |
| 3 | quantum risk sampling | 47 | 15 | μ-high |
| 4 | annealing problem | 41 | 14 | μ-high |
| 5 | hybrid pipeline | 33 | 11 | μ-high |
| 6 | option pricing | 29 | 10 | ν-candidate |
| 7 | CVaR objective | 24 | 9 | ν-candidate |
| 8 | error mitigation | 22 | 8 | μ-high |
| 9 | transaction-cost model | 16 | 6 | ν-candidate |
| 10 | regulatory backtest | 11 | 4 | ν-candidate |

K2 guard: μ/ν rank correlation 0.27 → OK [S-demo].

### 1.3 Frozen baseline (RR summary) [V; mechanics F]

```yaml
RR-id: RR-2026-quantfin-01
status: pre_registered
t0: 2021 (F2); t0-scan: grid 2019–2022, published
lag_zone: [2021-H2, 2022-H1] — excluded
dictionary: 236 units; sha256 b2ce…40af
measures: {mu: co-occurrence, nu: complement-deficit}
params: {m: 3, k: 3, W: 1y, z_screen: 2.5, z_confirm: 3.0, bh_q: 0.05, max_a: 10}
cohorts: QuantFinLedger × year; QuSwapFeed × year; adjacent half-years merged
n_min_hard: 10; n_min_work: 30
placebo: {n: 200, criterion: <= 5%}
baseline_pop: snapshot of 88 agents at t₀; sha256 e14a…7d22
nu_status: applicable
tooling: cli.py PASS; golden/nu/v1 MATCH [F f15/f21/f33]
```

Cohorts [S-demo]: preprints×2022 (n=61), preprints×2023 (n=55), repositories×2022–2023 (merged, n=24), preprints×2024 (n=47).

### 1.4 Measurement: top anomalous pairs

Screen z≥2.5 → 8 candidates (the limit of 10 not reached) [S-demo]:

```
K1. "CVaR objective" × "QAOA portfolio"                    obs=23 exp=6.1  z=4.6  cohorts: preprints 2022, 2023
K2. "transaction costs" × "variational solver"             obs=17 exp=4.9  z=4.0  cohorts: preprints 2022, repositories
K3. "regulatory backtest" × "risk sampling"                obs=12 exp=3.2  z=3.6  cohort: preprints 2023
K4. "option pricing" × "error mitigation"                  obs=14 exp=4.4  z=3.5  cohort: preprints 2022
K5. "annealing problem" × "transaction costs"              obs=11 exp=3.0  z=3.4  cohort: repositories
K6. "CVaR" × "annealing"                                   obs=13 exp=4.6  z=3.3  cohort: preprints 2023
K7. "backtest" × "hybrid pipeline"                         obs=9  exp=2.6  z=3.0  cohort: preprints 2024
K8. "risk sampling" × "CVaR"                               obs=24 exp=9.8  z=3.4  cohort: preprints 2022
```

After z=3.0 + BH q=0.05 (8 candidates — a strict correction):

| # | Pair | Cohorts ok | Enrich | z (max) | Verdict |
|---|---|---|---|---|---|
| K1 | CVaR×QAOA | 2 (2022, 2023) | 3.8×/3.5× | 4.6 | **over-represented** |
| K2 | costs×variational | 2 (2022, repo) | 3.5×/3.3× | 4.0 | **over-represented** |
| K8 | risk×CVaR | 1 | 2.4× | 3.4 | locally over-represented, ≥2 criterion not met |
| K3 | backtest×risk | 1 | 3.8× | 3.6 | not confirmed |
| K4 | option×mitigation | 1 | 3.2× | 3.5 | not confirmed |
| K5 | annealing×costs | 1 | 3.7× | 3.4 | not confirmed |
| K6 | CVaR×annealing | 1 | 2.8× | 3.3 | not confirmed |
| K7 | backtest×pipeline | 1 | 3.5× | 3.0 | not confirmed |

### 1.5 Three artifact checks

1. **Placebo:** 200 pairs → 6 hits (3.0%) ≤ 5% [S-demo] — valid but close to the boundary; the report notes "a field with high background connectivity, the test is weakened" [S].
2. **Permutation control:** p_perm(K1)=0.001, p_perm(K2)=0.004 — consistent [S-demo].
3. **Flags:** drift 13% — none; bearer 27% in K1 (two startup consortia produced over a quarter of the hits) — **bearer flag set**; K2 post-t₀ 0.29 — OK. Lag zone clean.

### 1.6 Verdict [S-demo; frame F]

**"TOPIC OCCUPIED" — two independent clusters confirmed.** (1) "CVaR objective × QAOA portfolio" and (2) "transaction costs × variational solver" are each over-represented in two cohorts. Financial quantum optimization is not "a cell nobody reached" but a field with established component bundles, reproduced in both academic and engineering fixations [S].

For a board mandate this reads cautiously: entering "just quantum portfolio optimization" means stepping into the confirmed cluster; differentiation is sought outside the confirmed pairs, and its reality was not separately verified by this audit [S]. What is NOT proven: practical superiority, hardware timelines, value. Per project reference №16, the report states which segments look occupied in open data as of the data-vintage date — nothing more.

### 1.7 What the client received [S-demo]

- A 12-page report with a map: two confirmed clusters, six unverified pairs, four "holes" with the "why the hole may be an artifact" block (the main candidate — closed corporate development).
- A page for the board: 1 page "what is shown / what is not shown", without promises [S].
- Appendices: RR.yaml, dictionary, t0_scan, manifest, commands, baseline_snapshot.
- Upsell white-space 19 900 ₽ [G; EN twin ≈ $249 [G]] — **converted**: a white report on the class "post-quantum cryptography of trading infrastructure" (a separate RR) [V].

---

## Layer 2. Extension pass — data detail

### 2.1 Full dictionary map [S-demo]

| Class | Units | Share | Examples |
|---|---|---|---|
| financial problems | 61 | 26% | portfolio, risk, hedge, pricing |
| quantum mechanics | 57 | 24% | QAOA, variational, annealing, sampling |
| hybrid wrapping | 49 | 21% | pre-processing, error mitigation, validation |
| contexts / data | 38 | 16% | backtest, regulation, market data |
| metrics | 22 | 9% | CVaR, Sharpe proxy, variance |
| other | 9 | 4% | residuals |

Coverage 90% — G4.4 GO. Stop-list: 19 universals ({quantum, algorithm, finance, optimization…}).

### 2.2 Cohorts [S-demo]

| Cohort | Cells | n | Status |
|---|---|---|---|
| preprints×2022 | 4→1 | 61 | OK |
| preprints×2023 | 4→1 | 55 | OK |
| preprints×2024 | 4→1 | 47 | OK |
| repositories×2022–2023 | 8→2 | 24 | OK, limited power |
| industrial reports×2023 | — | **7** | **closed**: few open fixations, a double survivorship bias [S] |

The closed cohort explains to the client: "industry is silent in open data — that is a limitation, not field silence" [S].

### 2.3 K1 dynamics by half-years [S-demo]

| Period | obs | exp | enrich |
|---|---|---|---|
| 2022-H2 | 10 | 2.6 | 3.8× |
| 2023-H1 | 8 | 2.2 | 3.6× |
| 2023-H2 | 5 | 1.5 | 3.3× |

A slight weakening of enrichment toward 2023-H2 — deliberately NOT interpreted (3 points); the report shows only the numbers [S].

### 2.4 Cross-carrier: academia vs open-source [S-demo]

- K2 is stronger in repositories (3.3× at a smaller n) — the engineering bundle "cost accounting" moves into code earlier than into preprints [S-interpretation; in the report — as a hypothesis].
- K1 is stronger in preprints — the academic format of CVaR formulations [S].

### 2.5 Parameter sensitivity [S-demo]

| Change | K1 | K2 |
|---|---|---|
| min_count 10→8 | yes (4.6→4.4) | yes (4.0→3.9) |
| exclusion of bearer consortia | yes (z 3.9) | yes (z 3.6) |
| W 1y→2y | yes, but the cohort criterion gets harder | yes |

All recalculations are post_hoc RRs; the main verdict line was not changed [F freeze rule].

---

## Layer 3. Extension pass — error and artifact analysis

### 3.1 What could have gone wrong [S]

1. **High background connectivity of the field:** quant-finance is written "in packages" (benchmarks copy each other's components) — placebo at 3.0% near the boundary. Patch: the report explicitly lowers the strength of the conclusion; a re-run after the next vintage is recommended [S].
2. **The hype wave of 2022–2023:** a publication surge could raise co-occurrence without substantive occupancy. The audit's answer: over-representation IS "hype in fixations", the measurable thing; substantive occupancy is not measurable [F a5-tech; S].
3. **Consortium bearer:** 27% of K1 hits from two startups — possibly one incubator. Disclosed; the exclusion is checked in robustness (§2.5).
4. **Dictionary synonymy:** "QAOA"/"variational quantum" — merged only by exact lemma; a dictionary variant was checked in post_hoc [S-demo].
5. **Client pressure on the verdict:** the board wanted "the window is open". The auditor refused to reword the conclusion; in the report the conclusion is separated from the recommendations, which the client builds themselves [F №16].
6. **The forecast trap:** "when will the hardware catch up" — removed at the interview; the report has zero words about timelines [F BOARD item 4].

### 3.2 Red team of the case [F a7-counter; application S]

| Attack | Applicability | Patch |
|---|---|---|
| t₀-scan fitting | t₀=2021 is convenient | the 2019–2022 scan is published; at t₀=2020 K1 is also confirmed — the verdict is robust [S-demo] |
| Goodhart selfing | the client could repeat the run | one run + a written refusal of iterations [F a7-counter] |
| Attack №5 | new consortia 2022+ | snapshot of 88 agents; drift 13% [F patch] |
| Atomization freedom | a "problems only" cut | gives K1 z=3.1 without K2 — the unpatchable DoF is disclosed [F a8-honest] |

### 3.3 "Not confirmed" items of the case [S-demo]

| # | Statement | Status |
|---|---|---|
| 1 | Completeness of QuantFinLedger (conferences with closed proceedings) | not confirmed |
| 2 | Industrial quantum pipelines | invisible by the frame |
| 3 | Practical superiority of the confirmed bundles | not measured |
| 4 | Dynamics after 2024 | outside the vintage |
| 5 | The link of over-representation with the hype cycle | not confirmed; a hypothesis for the next run |

---

## Layer 4. Extension pass — the "what if" variant [S-demo, counterfactual]

### 4.1 What-if A: the client ordered a white-label scan (4 900 ₽ [G] in the RU twin; ≈ $59 [G], 3 working days)

A white-label scan without the full baseline would give the frequency top: "QAOA portfolio" and "variational solver" — the same "occupied" conclusion, but without distinguishing "over-heated descriptors" (K8) from "fresh bundles" (K1). For a 3-year mandate the difference is critical: K8 is background, K1 is the active zone [S].

### 4.2 What-if B: a dictionary of quantum mechanics only

K1 and K2 disappear (their axes are financial atoms). K3/K7 remain with z<3.6 → a verdict of "not confirmed". This demonstrates: the correct dictionary = both axes of the intersection; otherwise the audit is blind in the field's main dimension [S].

### 4.3 What-if C: t₀ = 2020

Dictionary 209 units; window 2022–2024. K1 is confirmed (z=4.1/3.7), K2 — only in 2022 (3.4, one cohort). Verdict: "occupied, one cluster". The difference from the main run is in the number of clusters, not in the sign; both variants are published in t0_scan [S-demo].

### 4.4 What would have changed in communication with the board

With a "one cluster" verdict, the board page would say "density is confirmed narrowly"; with "not confirmed" (variant B) — "open data cannot confirm occupancy; the mandate decision cannot rest on this audit". Both letter drafts live in the chapter-8 method guide [G ch08].

---

## Layer 5. How to show the case to a buyer [S]

### 5.1 Resonance points

- Corporate quantum groups: "the board is tired of consensus opinions — here is a fixed vintage, hashes and a table".
- Investment committees: the case shows the difference between "confirmedly occupied" and "seems occupied".
- To consultants: a white report on an adjacent class as a separate SKU [G internal price list №9].

### 5.2 What must not be said

- "We'll predict when quantum advantage arrives" — forbidden [F BOARD item 4].
- "The topic is occupied, don't enter" — the client's decision; the audit delivers a map [F №16].
- "A guarantee of outpacing competitors" — a forbidden formulation [F internal legal framework §3].

### Appendix: case mini-FAQ

1. **"What is placebo 3%?"** Out of 200 random pairs for which there were no hypotheses, the test fired 6 times; the criterion is ≤5% — the test is valid, but the field is connected [S-demo].
2. **"Why aren't two consortia 'the whole industry'?"** That is only the open part; closed development is invisible — limitation №2 of §3.3.
3. **"Why wasn't the hardware assessed?"** A technology forecast is outside the subject and outside the honest frame [F BOARD item 4].
4. **"Can you run the same audit for post-quantum crypto?"** Yes — that was the upsell; a separate RR, a separate freeze [V].
5. **"You're not financial analysts?"** Correct: the audit is an analysis of open fixations, not investment advice [S internal legal framework §0].

---

## Appendix A. Full T-card of qualification [V]

```
T1 Dated stream: YES; QuantFinLedger (preprints 2016–2026) +
   QuSwapFeed (open-source repositories 2018–2026); open [V]
T2 Dictionary: extractable; units = problem × quantum mechanic × wrapping ×
   context; 236 units [V]
T3 Agents: preprint authors + maintainers; startup consortia merged via
   the open ownership registry [V]
T4 Population: ~163 post-t₀ fixations, 88 agents; cohorts 24–61 [V]
T5 Chance: hypergeometric + permutation control [V]
T6 Regime: R-type (a mature dense stream, a 3-year window) [G-estimate]
T7 Flags: high background connectivity of the field (placebo 3.0% near the
   boundary); the 2022–2023 hype wave raises co-occurrence mechanically [S]
Qualification verdict: AUDIT POSSIBLE (full, conclusion strength limited by connectivity) [V]
```

## Appendix B. Economics of hours (internal accounting, [S-demo])

| Stage | Hours | Comment |
|---|---|---|
| Interview + brief | 2.0 | removing the "when will the hardware catch up" request |
| Qualification | 2.5 | |
| Freeze + RR | 3.0 | scan 2019–2022 |
| Dictionary | 7.0 | the QAOA/variational synonymy |
| Baseline | 5.0 | |
| Run + screen | 3.5 | 8 candidates |
| Checks | 4.5 | placebo at the boundary — double re-check |
| Report + the board page | 9.5 | |
| QA | 2.5 | |
| Total | 39.5 | timeline 7 working days [F project reference 5–7] |

## Appendix C. Vintage and manifest [V]

```
manifest.json:
  source: quantfinledger-dump-20261018.tar.gz  sha256 3aa1…c89e
  source: quswapfeed-export-20261018.jsonl     sha256 b47c…1f60
  snapshot_id: SNAP-8869
  vintage_date: 2026-10-18
  dictionary_sha256: b2ce…40af
  baseline_snapshot_sha256: e14a…7d22
  commands.txt: python 3.11.7, cli.py 1.4.2, seed=20261018
```

## Appendix D. Chapter-8 QA checklist [S-demo]

- [x] Summary ↔ body ↔ appendices
- [x] Disclaimers 1–6 verbatim
- [x] grep of forbidden formulations — clean
- [x] Zero words about quantum-hardware timelines (checked by searching "2029", "decade")
- [x] The board page contains only numbers from the report body
- [x] Bearer 27% + robustness without the consortia
- [x] "Not confirmed" — 5 items
- [x] No personal data

## Appendix E. Revision journal

**Revision 1 — the skeptical buyer's eyes [S]:**
1. The board reads one page — the separate "shown / not shown" page was rewritten from scratch: first what was measured, then what was not, and at the end — that the decision is the client's.
2. The placebo at 3.5% near the boundary was frightening — an explicit lowering of conclusion strength was added instead of concealment: a skeptic values an admitted weakness over feigned confidence.
3. Removed the phrase "the window is closing" — a temporal forecast, forbidden by the frame.

**Revision 2 — the honesty editor's eyes [S]:**
1. Labeling: 5 places with numbers lacking [S-demo] fixed.
2. Checked that K8 (over-heated) is not presented as "news" — in the summary with a special mark.
3. Cross-check with BOARD item 4: zero predictive formulations.
4. Disclaimer 6 (conflict of interest) placed on the same page as the client's recommendations — where it matters most.

## Appendix F. Acceptance mini-dialogue [V]

> **Board (client's quote):** We were told quantum optimization is hype. You say it's occupied?
> **Auditor:** Hype IS over-representation in fixations, and it is confirmed in two bundles. But the occupancy of a field ≠ practical maturity: we did not measure and cannot measure superiority.
> **Board:** Then why your report?
> **Auditor:** So that the mandate is decided by a fixed map with a date, not by a consensus opinion that has neither a date nor a hash.

## Appendix G. Case glossary [S]

- **CVaR objective** — a risk function in optimization; the K1 axis.
- **Error mitigation** — compensation of quantum-hardware noise; a μ-high atom.
- **Background connectivity** — a property of a field where benchmarks copy each other's components; it weakens the placebo test.
- **Bearer consortium** — two startups that produced 27% of K1's hits.

## Appendix H. What this case does NOT prove [S]

1. The practical superiority of quantum bundles over classical ones.
2. Hardware timelines — outside the subject forever [F BOARD item 4].
3. The freeness of the periphery (K3–K7) — deficit was not tested.
4. The completeness of closed corporate programs.
5. The investment advisability of the mandate.

## Appendix I. Dictionary stop-list and synonym policy [S-demo]

Stop-list (19 universals): quantum, qubit, algorithm, finance, financial, optimization, portfolio, computing, hybrid, machine, learning, neural, benchmark, simulation, solver, circuit, gate, noise, entanglement.

Note: "QAOA portfolio" remains a unit although it contains "portfolio" from the stop-list — a compound term with component load; the same rule as in c04 [S].

Synonym policy:
1. "QAOA"/"variational quantum" — separate units; merging them in a post_hoc robustness check showed K1's stability.
2. "Annealing"/"отжиг" — parallel units; no cross-language merging was performed (not confirmed).
3. Hardware device and vendor names are not units (protection against dictionary bearer inflation).

Granularity: 4 axes; both "financial problem" and "quantum mechanic" axes are mandatory (what-if B showed why one cannot be cut) [S].

## Appendix J. Cross-check with the project reference

| project reference file | What the case took from it |
|---|---|
| NOTES.md (a8-procedure) | the 5-step procedure, R regime |
| NOTES.md (a7-counter) | Goodhart selfing, attack №5, t₀-scan |
| NOTES.md (a6-bearers) | the carrier-selection logic |
| internal reference §1.5 | disclaimers 1–6 |
| internal price list №9 | the white-space upsell 19 900 ₽ [G] |
| internal rule №16 | separating the map from the decision |
| BOARD item 4 | zero predictions about hardware and timelines |

## Appendix K. Typical objections to this case [S]

1. **"The quantum topic is pure hype; your metric measures hype, not science."** — True and admitted: over-representation in fixations is the measurable part of the hype; substantive value is not measured, and the report says so directly.
2. **"Placebo 3.5% — almost a failed criterion."** — The criterion is ≤5%; the margin is small, the conclusion strength is lowered by an explicit line in the summary [S-demo].
3. **"Are two consortia the whole industry?"** — No: only the open part; closed programs are invisible (limitation №2, §3.3).
4. **"Why is there no hardware forecast?"** — A forecast is outside the subject and outside the honest frame [F BOARD item 4]; whoever promises one breaks the rule.
5. **"Are you financial analysts?"** — No; information-analytical services, not investment advice [S internal legal framework §0].

## Appendix L. Portability checklist for a real order [S]

- [ ] Test the field's connectivity in the pre-census (placebo-risky domains)
- [ ] Separate "over-heated" and "fresh" bundles in the summary from the first draft
- [ ] Prepare a separate page for senior management (do not compress 12 pages)
- [ ] Hold the frame "zero technology predictions" firmly
- [ ] File the upsell as a separate RR; do not silently expand the subject

## Appendix M. Order chronology [S-demo]

| Date | Event |
|---|---|
| 2026-10-13 | inbound request; the "when will the hardware catch up" request removed |
| 2026-10-14 | interview; agreement on the subject; 50% prepayment |
| 2026-10-16 | QuantFinLedger + QuSwapFeed vintage; SNAP-8869 |
| 2026-10-16–17 | t₀-scan 2019–2022; RR-2026-quantfin-01 |
| 2026-10-17–19 | dictionary of 236 units; the QAOA/variational synonymy |
| 2026-10-19 | baseline: 88 agents; cohorts |
| 2026-10-20 | run: 8 candidates |
| 2026-10-21 | checks: placebo 6/200 at the boundary — double re-check |
| 2026-10-23–27 | report + the board page |
| 2026-10-27 | QA; revisions; sent |
| 2026-11-03 | acceptance; 50% post-payment |
| 2026-11-05 | the white-space upsell (post-quantum crypto) — start [V] |

## Appendix N. Deliverable package contents [S-demo]

```
deliverable_RR-2026-quantfin-01/
  report.pdf                 12 pages                              ✓
  board_page.pdf             1 page "shown / not shown"            ✓
  RR.yaml                    content_hash a93e…2c57                ✓
  dictionary.csv + .sha256   236 units                             ✓
  t0_scan.csv                grid 2019–2022                        ✓
  baseline_snapshot.csv      88 agents                             ✓
  manifest.json              QA-verified                           ✓
  commands.txt               versions + seed                       ✓
  STATUS.txt                 STATUS: DONE
```

STATUS: DONE
