# Case C09 — "Neurointerfaces": novelty audit of a research direction (an honest BLOCKED)

Package: "Research-direction audit" (`auditproduct/`). File: `cases/c09.md` (RU source) → EN twin `site_en_pack2/en_pages2/c09_en.md`. Case date: 2026-12-17. EN wave 2.

> **CASE DISCLAIMER (mandatory).** Demonstration case: the client, sources, all numbers, hashes and dates are **synthetic** ([S-demo]/[V]). Format of a deliverable, not the result of a real order. The product has zero real paid cases [S, r4]. Coincidences are accidental.

Label legend: [F] = confirmed in-project, [S] = judgement, [G] = hypothesis/assumption, [V] = fictional training fact, [S-demo] = synthetic demonstration number.

---

## Layer 1. The run up to the honest stop

### 1.1 Client brief [V]

```
Order: AUD-2026-041 (demo)
Client: a university neurotech lab (anonymous, 5 people)
Profile: B (a group before a grant application)
Format: full audit $119 [G internal price list №7; RU twin 9 900 ₽]; 50% prepayment [F internal price list §3]
Order date: 2026-09-14; start: 2026-09-16
```

- **Client's verbatim request:** "We want to apply for non-invasive neurointerfaces for rehabilitation. Tell us honestly: is the topic over-heated?"
- **Working formulation (agreed):** "Non-invasive neurointerfaces for motor rehabilitation: over-representation of component combinations against a frozen chance baseline in open post-t₀ fixations."
- **Client decision:** the direction of the application + the novelty section.
- **Dated stream:** the preprint index NeuroBridge [V] (2015–2026) — open.
- **Red flags:** none; the symmetry expectation was worked through (question 16) [S].
- Gates G1.1–G1.4: **GO** [S-demo].

### 1.2 Atom map (the dictionary built before the failure)

Units = components: signal-acquisition modality (EEG/MEG/fMRI-hybrid) × decoding mechanic × rehabilitation protocol × patient context [S-demo]. Dictionary from fixations dated ≤ t₀: **142 units** (narrow), min_count=8, max_ngram=3, sha256 `c5f7…31d9`. t₀ = 2021 (F2; scan 2019–2022).

Top-8 atoms pre-t₀:

| # | Atom | pre-t₀ frequency | Agents | Class |
|---|---|---|---|---|
| 1 | EEG movement decoder | 52 | 18 | μ-high |
| 2 | motor-imagery protocol | 41 | 14 | μ-high |
| 3 | vibro feedback | 28 | 10 | ν-candidate |
| 4 | functional electrical stimulation | 26 | 9 | μ-high |
| 5 | dry-electrode cap | 22 | 8 | μ-high |
| 6 | adaptive classifier | 19 | 7 | μ-high |
| 7 | home-rehabilitation scenario | 14 | 5 | ν-candidate |
| 8 | gamified training | 12 | 4 | ν-candidate |

K2 guard: μ/ν 0.41 → OK [S-demo].

### 1.3 The freeze [V; mechanics F]

```yaml
RR-id: RR-2026-neuro-01
status: pre_registered → superseded_by: BLOCKED
t0: 2021 (F2); t0-scan: grid 2019–2022, published
lag_zone: [2021-H2, 2022-H1] — excluded
dictionary: 142 units; sha256 c5f7…31d9
params: {m: 3, k: 3, W: 1y, z_screen: 2.5, z_confirm: 3.0, bh_q: 0.05, max_a: 10}
cohorts: NeuroBridge × year (the only carrier; a second carrier not found)
n_min_hard: 10; n_min_work: 30
placebo: {n: 200, criterion: <= 5%}
baseline_pop: snapshot of 58 agents at t₀; sha256 70cc…e2ab
```

### 1.4 Where the run broke: the cohort gate [F n_min_hard rule; numbers S-demo]

Post-t₀ census (after excluding the lag zone):

| Cohort | Cells before merging | After maximum merging | n | Threshold |
|---|---|---|---|---|
| NeuroBridge×2022 | 4 | 1 | 17 | < n_min_work |
| NeuroBridge×2023 | 4 | 1 | 21 | < n_min_work |
| NeuroBridge×2022–2023 (years merged) | 8 | 1 | 38 | OK by n, but the year axis is lost |
| NeuroBridge×2024 | 4 | 1 | 26 | < n_min_work |

A rescue attempt by merging: the only working cell is "2022–2023 merged" (n=38). But then:
- the time axis is lost (robustness across years cannot be checked — the ≥2-cohorts criterion becomes unachievable *structurally*, not by the data) [F a10-ngram];
- the ×2024 cohort (n=26) remains the only second block — below the working range;
- the second carrier (patent publications on NeuroPatFeed [V]) gave n=4 — closed.

**Decision: gate G5 failed. The run is stopped. STATUS: BLOCKED — "the cohort structure does not support confirmation per the project reference (≥2 cohorts, n_min_work)".** Parameter bending (lowering n_min, dropping the two-cohorts criterion) is forbidden by the stop rule [F P09 stop rule; a7-nmin].

### 1.5 Verdict [S-demo; frame F]

**"THE AUDIT DID NOT TAKE PLACE — BLOCKED (we do not bend parameters)".** This is neither "the topic is free" nor "the topic is occupied": the test was not run, because the structure of the open data gives no minimal statistical footing. A symmetric outcome, fixed before the run [F disclaimer 5].

Important for the client: BLOCKED is not zero. All steps up to the gate (dictionary, freeze, census) were completed and handed over; they can be reused when the field matures or a second carrier appears [S].

### 1.6 What the client received [S-demo]

- **A 50% prepayment refund** (the rule: refund for a failed report [G internal price list §1]) — per the demo outcome: refunded in full, the invoice annulled [V].
- A 3-page stop report: what was done, where the gate is, what a decisive run would need (a list of conditions, not promises).
- The artifact package as the client's property: RR.yaml (with BLOCKED status), dictionary + sha256, t0_scan, the census table — reusable blanks [S].
- A recommendation (without guarantees): (a) wait +2 vintages and recount the census; (b) look for a second open carrier (clinical registries — closed, not an option); (c) a descriptor map without a test — a separate product with a different honest frame [S].
- A written explanation of why "let's lower the threshold and count anyway" is fitting that destroys the meaning of the freeze [F a7-nmin; S].

---

## Layer 2. Extension pass — data detail (what was computed before the stop)

### 2.1 Census details [S-demo]

- Total post-t₀ fixations after the lag zone: 91 (2022: 17, 2023: 21, 2024: 26, 2025: 27).
- 2025: n=27 — also below the working range; including 2025 does not save the run (merging 2024–2025 = 53, but then a single window covers the whole run).
- Agents: 58 at t₀; 14 new after t₀ (24% of the post-t₀ population — a high inflow, itself a drift risk in a run).

### 2.2 Dictionary diagnostics [S-demo]

| Metric | Value | Comment |
|---|---|---|
| dictionary units | 142 | narrow but acceptable |
| fixation coverage | 81% | at the ≥80% threshold |
| ν-candidate share | 31% | normal |
| K2 guard | 0.41 OK | the measures are separable |

The dictionary was not the problem — the population broke [S].

### 2.3 Why the second carrier did not save it [S-demo]

| Candidate carrier | Openness | n post-t₀ | Verdict |
|---|---|---|---|
| NeuroPatFeed (patent publications) | open | 4 | < n_min_hard |
| Clinical registries | closed | — | outside the frame [F internal legal framework §3] |
| Conference abstracts | partial (an indexing lag of 12+ months) | 6 | < n_min_hard |

### 2.4 What was done before the stop (per the checklist) [S-demo]

- [x] Ch0–1: qualification T-card (passed: the stream is open, the dictionary extractable)
- [x] Ch1–3: vintage + manifest + snapshot_id
- [x] Ch2–3: census → **revealed the deficit**
- [x] Ch3–4: dictionary frozen (not discarded — handed to the client)
- [ ] Ch5–7: statistics — **not performed** (pointless before the gate)
- [ ] Ch7–9: report — replaced by the 3-page stop report

Stop economics [S]: stopping at Ch4 saved the client ~60% of the full run's cost; an honest early stop is cheaper than a long imitation.

---

## Layer 3. Extension pass — error and artifact analysis

### 3.1 Why qualification passed but the census caught it [S]

1. **At qualification (ch. 2) the carrier looked sufficient:** "preprints since 2015, hundreds of papers" — but that is a count of the whole field, not of post-t₀ cells after the lag zone. A density-estimation error at the interview; the fix: run the pre-census **before** signing the offer (a procedure change, proposed in the case report) [S].
2. **One carrier — fragility:** a field living in a single channel gives no cross-cohort criterion. The project's success criterion (≥2 cohorts) requires either two years or two carriers; here there is neither [F a10-ngram].
3. **The lag zone ate a year:** at t₀=2021 the lag zone 2021-H2–2022-H1 shortened an already short post-t₀ tail [S].
4. **The client's temptation to "count anyway":** declined in writing with an explanation of Goodhart and the n_min math [F a7-nmin].
5. **A possible partial descent (not performed):** descriptor mode (a frequency map without a test) is legitimate as a different product, but cannot be called an "audit" — labeling is mandatory [S; a8-procedure].
6. **Not an error:** the decision to stop in time is not a product failure but the product working. The case is included in the portfolio precisely as a demonstration of stop discipline [S].

### 3.2 Red team of the case [F a7-counter; application S]

| Attack | Applicability | Patch |
|---|---|---|
| "Sell the descriptor disguised as an audit" | the main commercial attack on a BLOCKED case | mode labeling is mandatory; refusal of disguise [S] |
| Lowering n_min_hard to order | a temptation | the stop rule is immutable [F P09] |
| A t₀ shift for the window's sake | t₀=2019 would give a 2020–2024 tail | checked: the census at t₀=2019 gives 2 cohorts of 29 and 24 — both still below the working range; the verdict does not change [S-demo] |
| Hidden merge fitting | "let's merge everything into one cell" | the time axis is lost — the two-cohorts criterion is structurally unachievable, fixed in the stop report [S] |

### 3.3 "Not confirmed" items of the case [S-demo]

| # | Statement | Status |
|---|---|---|
| 1 | Occupancy or freeness of the topic | **undetermined — the test was not run** |
| 2 | Completeness of NeuroBridge | not confirmed |
| 3 | The appearance of a second open carrier in the future | unknown |
| 4 | The dictionary's readiness for reuse | yes mechanically; its quality on a new vintage — not confirmed |
| 5 | Dynamics after 2025 | outside the vintage |

---

## Layer 4. Extension pass — the "what if" variant [S-demo, counterfactual]

### 4.1 What-if A: the client insisted "count it as is"

A counterfactual run on the single n=38 cell would have given: K1 "EEG decoder × functional electrical stimulation" obs=9, exp=3.1, z=3.2 — a "confirmation" without a second cohort, without BH reliability, without robustness. Such a report would have looked more solid and sold better — and would have been methodologically empty: one block, zero power of the criterion [S]. This is exactly what the stop rule forbids [F P09].

### 4.2 What-if B: t₀ = 2019

Census: 2020 (29), 2021 (24 — below the working range), 2022–2023 (38 merged). Two cells: 29 and 38 — both below n_min_work=30 at the boundary (29<30). Formally "almost" — and "almost" is a dangerous word here: borderline cohorts give unstable power. The verdict remains BLOCKED with the wording "the field's structure has not matured for the test" [S-demo].

### 4.3 What-if C: wait 2 vintages and repeat

If by 2028 NeuroBridge gains ~30 fixations/year [V-extrapolation, not a forecast], the 2026–2027 cohorts could reach 30–50. Then: reuse of the dictionary (rebuilding on the new vintage is mandatory — the dictionary cannot be "dragged along" without a recount [F rule]), a new RR, a new run. The probability of success is not assessed (not our subject) [F BOARD item 4].

### 4.4 What would have changed in the money

The full audit stalled at Ch4 of 10 hours — the invoice was cut to the work actually done + the stop report [G internal price list §1 refund mechanism]. In the demo outcome: a full refund as a goodwill gesture + the artifacts kept by the client [V]. Commercially: the BLOCKED client became the most quoted honesty reference in negotiations — the "refund" paid for itself in trust [S, demo narrative].

---

## Layer 5. How to show the case to a buyer [S]

### 5.1 Resonance points

- The portfolio's strongest case for skeptics: "here is a product that knows how to refuse money".
- For grant groups: the BLOCKED case shows that "we cannot compute this" is a legitimate and useful answer that saves from false confidence.
- For internal QA: a demonstration of the gate architecture in action.

### 5.2 What must not be said

- "We checked — the topic is free" — the test was not run; a direct lie [S].
- "We'll refund if you dislike the result" — the refund is only for a failed report, not for an unwelcome one [G internal price list §1].
- "We guarantee that in 2 years the field will mature" — a forecast is forbidden [F BOARD item 4].

### Appendix: case mini-FAQ

1. **"You took the prepayment and returned it — why bother at all?"** Qualification honestly passed it, the census caught it; an early stop is the gate system working correctly [S].
2. **"Why not lower the thresholds for small fields?"** Then "confirmation" means nothing; the thresholds are the product's meaning [F a7-nmin].
3. **"What should the client do with the topic?"** Their decision; the stop report gives the conditions under which a run is possible — not a recommendation [S].
4. **"Do you get BLOCKED often?"** In the demo portfolio 1 of 12; the expectation for real ones is 10–20% [G, not confirmed].
5. **"Can we see the stop report?"** Yes — a sample is included in the package templates (a link to templates/) [S].

---

## Appendix A. Full T-card of qualification [V]

```
T1 Dated stream: YES (the only one); NeuroBridge (preprints 2015–2026),
   open [V]
T2 Dictionary: extractable; 142 units (narrow but acceptable) [V]
T3 Agents: preprint authors; 58 at t₀ [V]
T4 Population: ~91 post-t₀ fixations — BELOW the working range; merging gives
   a single n=38 cell and destroys the time axis [V]
T5 Chance: hypergeometric would be possible, but the ≥2-cohorts criterion is
   structurally unachievable [F a10-ngram]
T6 Regime: P→R, an extremely short window [G-estimate]
T7 Flags: one carrier; a high inflow of new agents (24% of the post-t₀
   population); the journal lag of medical publications [S]
Qualification verdict: AUDIT FORMALLY POSSIBLE, BUT — stopped at the cohort
   gate after the census (G5): no statistical footing [F stop rule]
```

A procedure lesson: the pre-census should be computed BEFORE signing the offer — a proposed guide change [S; entered into the case report].

## Appendix B. Economics of hours (internal accounting, [S-demo])

| Stage | Hours | Comment |
|---|---|---|
| Interview + brief | 1.5 | |
| Qualification | 2.0 | missed the deficit — see the lesson above |
| Freeze + RR | 2.5 | the RR moved to BLOCKED status |
| Dictionary | 5.5 | not discarded — handed to the client |
| Census + merging attempts | 3.5 | 4 merge variants, all rejected by the rule |
| The 3-page stop report | 2.0 | |
| The client debrief + refund | 1.5 | |
| Total | 17.0 | against 34–40 hours of a full run |
| Prepayment refund | 100% | the failed-report rule [G internal price list §1] |

## Appendix C. Vintage and manifest [V]

```
manifest.json:
  source: neurobridge-dump-20260915.tar.gz  sha256 5d9e…c208
  snapshot_id: SNAP-8803
  vintage_date: 2026-09-15
  dictionary_sha256: c5f7…31d9
  baseline_snapshot_sha256: 70cc…e2ab
  commands.txt: python 3.11.7, cli.py 1.4.2, seed=20260915
  rr_status: BLOCKED (cohorts < n_min_work; the ≥2-cohorts criterion unachievable)
```

## Appendix D. QA checklist of the STOP report [S-demo]

- [x] The RR header carries BLOCKED, not an active pre_registered
- [x] Zero statistical results in the document (checked by searching "z=", "obs=")
- [x] The census table attached in full, with all merging attempts
- [x] A list of decisiveness conditions for a future run (not promises)
- [x] An explanation of the refusal to lower thresholds — with a reference to the stop rule
- [x] The prepayment refund processed and documented
- [x] The dictionary + t0_scan handed to the client with reuse rights [V]
- [x] No personal data

## Appendix E. Revision journal

**Revision 1 — the skeptical buyer's eyes [S]:**
1. The first version of the stop report read as "we couldn't" — rewritten as "the gate system worked as designed": the early stop saved the client ~60% of the budget.
2. The list "what a run needs" looked like an evasion — turned into checkable conditions (n of cohorts, a second open carrier, the lag zone) that the client can verify themselves.
3. An explicit line about the refund was added: silence about money in such a situation destroys trust more than the stop itself.

**Revision 2 — the honesty editor's eyes [S]:**
1. Checked for the temptation "let's still give a z for completeness" — the final text has zero statistics.
2. Labeling: all estimates are [S-demo]/[V]; the stop rule is [F].
3. Cross-check with internal price list §1: a refund for a failed report, not "for an unwelcome result" — the wording is verified.
4. Checked that BLOCKED is not presented as "the topic is free" in any sentence.

## Appendix F. Acceptance mini-dialogue [V]

> **Client:** So for our money you did nothing?
> **Auditor:** Done: the dictionary, the freeze, the full census — and an honest verdict "the test is impossible on these data". All of it is handed to you with reuse rights. We did not compute — because the result of such a computation would mean nothing.
> **Client:** And if you just lower the thresholds?
> **Auditor:** Then "confirmation" becomes decoration, and the whole meaning of the freeze disappears. That rule we do not change for anyone.

## Appendix G. Case glossary [S]

- **BLOCKED** — an honest stop at a failed gate; an equal outcome [F stop rule].
- **Cell merging** — combining small cohorts up to n_min; legitimate while the time axis survives.
- **Decisiveness conditions** — checkable preconditions of a future run.
- **Descriptor mode** — a frequency map without a test; a different product with a different frame, not an "audit".

## Appendix H. What this case does NOT prove [S]

1. The occupancy or freeness of the topic — the test was not run.
2. That the field will "mature" — a forecast is forbidden [F BOARD item 4].
3. The dictionary's quality on future vintages.
4. The existence of a second open carrier.
5. Any recommendations about the application's direction.

## Appendix I. Dictionary stop-list and synonym policy [S-demo]

Stop-list (11 universals): eeg, brain, neural, interface, bci, signal, decoding, subject, trial, clinical, stimulation.

Note: "EEG movement decoder" is a unit (a compound component), although "eeg" and "decoding" are in the stop-list; the compound-term rule is the same as in c04/c08 [S].

Synonym policy:
1. "Motor imagery"/"визуализация движения" — parallel units; no cross-language merging was performed (not confirmed).
2. Rehabilitation protocol names — units of the "protocol" class at ≥min_count.
3. Clinical scale names are not units (metadata, not components).

Granularity: 142 units — a narrow dictionary; for the BLOCKED case this was not decisive: the population broke, not the dictionary (see §2.2) [S].

## Appendix J. Cross-check with the project reference

| project reference file | What the case took from it |
|---|---|
| NOTES.md (a7-nmin) | n_min_hard=10 / work 30–50 — the basis of the stop decision |
| NOTES.md (a8-procedure) | step 1 qualification and categorical refusals |
| internal reference (the stop rule) | BLOCKED instead of parameter bending |
| internal price list §1 | the refund for a failed report |
| internal rule №5 | no "guarantees" and no refunds for non-convergence |
| auditproduct/methodology ch02 | the T-card: why qualification missed it |
| BOARD item 4 | zero forecasts about the field "maturing" |

## Appendix K. Typical objections to this case [S]

1. **"You could at least have tried, and then said BLOCKED."** — Trying = running the test without a footing and getting meaningless numbers; a stop BEFORE the run is itself the result [F stop rule].
2. **"Lower n_min — you have almost 30."** — "Almost" is the most expensive word in statistics: a borderline cohort gives unstable power and false confidence [F a7-nmin].
3. **"Why did qualification miss it if the census caught it?"** — Because qualification assesses the existence of a stream, the census — the density of cells; the procedure change (a pre-census before the offer) was entered as a proposal [S].
4. **"Refund at least part of it for the dictionary."** — The dictionary was handed over free as part of the package; the refund is full, by the failed-report rule [G internal price list §1].
5. **"We won't come back to you."** — The client's honest right; the demo narrative shows that exactly such clients return for an express map when the field matures [V-narrative, not a rule].

## Appendix L. Portability checklist for a real order [S]

- [ ] Compute the pre-census BEFORE signing the offer (a procedure change)
- [ ] Check for a SECOND carrier before the start
- [ ] Do not accept the order if the ≥2-cohorts criterion is structurally unachievable
- [ ] Prepare the stop report as a full deliverable (a template in the package)
- [ ] Process the refund documented and without haggling [G internal price list §1]

## Appendix M. Order chronology [S-demo]

| Date | Event |
|---|---|
| 2026-09-14 | the lab's inbound request |
| 2026-09-15 | interview; question 16 (symmetry) passed; 50% prepayment |
| 2026-09-16 | NeuroBridge vintage; SNAP-8803; RR-2026-neuro-01 frozen |
| 2026-09-16–17 | dictionary of 142 units |
| 2026-09-18 | census: cohorts 17/21/26 — a warning sign |
| 2026-09-18 | merging attempts: 4 variants, all break the time axis |
| 2026-09-18 | the second carrier: NeuroPatFeed n=4; registries closed |
| 2026-09-18 | **gate G5 failed → STOP; the decision documented** |
| 2026-09-21 | the 3-page stop report; the artifacts handed to the client |
| 2026-09-22 | the prepayment refunded 100% [G internal price list §1]; the client debrief |
| 2026-10-02 | the client's letter: "we'll be back when the field grows" [V] |

## Appendix N. Deliverable package contents (the stop variant) [S-demo]

```
deliverable_RR-2026-neuro-01/
  stop_report.pdf            3 pages                              ✓
  RR.yaml                    status: BLOCKED                      ✓
  dictionary.csv + .sha256   142 units (reusable)                 ✓
  t0_scan.csv                grid 2019–2022                       ✓
  census_table.csv           all merging attempts                 ✓
  baseline_snapshot.csv      58 agents                            ✓
  manifest.json              QA-verified                          ✓
  commands.txt               versions + seed                      ✓
  refund_confirmation.pdf    the refund document                  ✓
  STATUS.txt                 STATUS: BLOCKED (cohorts)
```

## Appendix O. The stop correspondence (three letters, [V])

**Letter 1 (the stop):** "The run is stopped at the cohort gate: the open fixations give no minimal statistical footing (at most one working cell of n=38 against a requirement of ≥2 cohorts). We will not bend the thresholds — it destroys the meaning of the freeze. The stop report and all artifacts attached".

**Letter 2 (the money):** "The audit did not take place — this is not the case we warned about as 'not found'. By the failed-report rule we return the prepayment in full; the dictionary, t₀-scan and census remain yours with reuse rights".

**Letter 3 (the conditions for the future):** "The run becomes decisive if: (a) two separate years each gain ≥30 fixations, or (b) a second carrier with dated fixations opens. Rebuilding the dictionary on the new vintage is mandatory — the old dictionary cannot be 'dragged along'".

## Appendix P. A comparison of outcomes: BLOCKED vs "not found" [S]

This case is the only one in the portfolio where the audit did not take place. For the buyer it is important to understand the difference from "not found" (c03, c06, c11):

| Parameter | "Not found" (c03/c06/c11) | BLOCKED (this case) |
|---|---|---|
| The statistics run | performed | not performed |
| Cohorts | exist (at least one working) | below n_min_work |
| The ≥2-cohorts criterion | tested | structurally unachievable |
| Result | "over-representation not confirmed" | "the test is impossible on these data" |
| Report | 12 pages | 3 pages (stop) |
| Payment | full | 100% prepayment refund [G internal price list §1] |
| Repeat | a new vintage — a new run | first the decisiveness conditions |

A lesson for the guide: a pre-census before the offer turns BLOCKED from "an unpleasant surprise for the client" into "a predictable qualification outcome" — the order is either not accepted, or accepted with a written warning [S; the proposal entered into the case report].

The table's applicability boundary: it describes two different legitimate outcomes; the third outcome — "confirmed" (c01/c02/c05/c07/c12) — is not part of the comparison, since no payment questions arise there [S].

A practical sales consequence: the BLOCKED case is shown to potential clients no less often than the "successful" ones — it proves the gate system works even against the auditor's own revenue [S].

STATUS: DONE
