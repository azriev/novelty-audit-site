# Case C01 — "LLM agents for legaltech": novelty audit of a research direction

Package: "Research-direction audit" (`auditproduct/`). File: `cases/c01.md` (RU source) → EN twin `site_en_pack2/en_pages2/c01_en.md`. Case date: 2026-12-17. EN wave 2.

> **CASE DISCLAIMER (mandatory).** This is a **demonstration case**: the client, data sources, all numbers, hashes and dates are **synthetic** ([S-demo]/[V]). The case shows the format and discipline of a deliverable, not the result of a real order. The product has zero real paid cases [S, r4]. Any resemblance to real directions or service names is coincidental.

Label legend: [F] = confirmed in-project (project reference files), [S] = judgement, [G] = hypothesis/assumption, [V] = fictional training fact, [S-demo] = synthetic demonstration number.

---

## Layer 1. First variant of the audit (base run)

### 1.1 Client brief [V]

```
Order: AUD-2026-021 (demo)
Client: 4-person team, legaltech product for small law firms (anonymous)
Profile: V (engineering/product team before R&D launch)
Format: full audit $119 [G internal price list №7; RU twin 9 900 ₽]; 50% prepayment [F internal price list §3]
Order date: 2026-11-28; start: 2026-11-30
```

- **Client's verbatim request:** "We want to build LLM agents that handle small-business contract correspondence. It seems all legaltech agents are about courts and case-law search, not contract routine. Is the topic taken?"
- **Working formulation (agreed):** "Autonomous LLM agent systems for small-firm contract routine: drafts, clause cross-checks, obligation tracking. Is anything over-represented in post-t₀ fixations against a frozen chance baseline; where the field is dense, where data are missing."
- **Client decision:** a go/no-go on a 2-year R&D direction + grant application structure.
- **Dated stream candidates:** open registry of open-source repos LexForge [V] (releases with second-level dates, 2019–2026) + preprint server CaseLex [V] (legal tech, submission dates 2018–2026).
- **Red flags:** the client first asked "do you guarantee we won't be outrun?" — the expectation was removed at the interview (question 16, §1.4 ch01); after removal, no flags.
- Gates G1.1–G1.4: **GO** [S-demo].

### 1.2 Atom map (dictionary)

Units = system components: n-grams of CaseLex titles/abstracts + LexForge module names. The dictionary was built **only** from fixations dated ≤ t₀, sha256 `9a1d…f03c` [V]. Total: **198 units**, min_count=10, max_ngram=3 [S-demo].

Top-10 atoms pre-t₀ (t₀ = 2023, rule F2 "fixed year"; rationale — the year of mass agent-framework releases [V]):

| # | Atom | pre-t₀ frequency | Agents | Class |
|---|---|---|---|---|
| 1 | case-law search | 47 | 14 | μ-high |
| 2 | lawyer agent | 39 | 11 | μ-high |
| 3 | citation verifier | 26 | 9 | μ-high |
| 4 | lawsuit classifier | 21 | 7 | μ-high |
| 5 | contract draft | 18 | 6 | ν-candidate |
| 6 | clause cross-check | 15 | 5 | ν-candidate |
| 7 | obligation tracking | 13 | 5 | ν-candidate |
| 8 | legal-cost breakdown | 12 | 4 | ν-candidate |
| 9 | multilingual contract | 11 | 4 | ν-candidate |
| 10 | penalty calculator | 10 | 3 | ν-candidate |

K2 guard: rank correlation μ/ν = 0.35 → measures are separable, no "nu ≈ frequency" flag [F §1.2 skeleton P09; value S-demo].

### 1.3 Frozen baseline (RR summary) [V; mechanics F]

```yaml
RR-id: RR-2026-legtech-01
status: pre_registered
t0: 2023 (rule F2); t0-scan: full, grid 2021–2024 (Appendix C)
lag_zone: [2023-H2, 2024-H1] — excluded from observation and background
dictionary: 198 units; sha256 9a1d…f03c; frozen before post-t₀ reveal
measures: {mu: co-occurrence, nu: complement-deficit}   # [F K2]
params: {m: 3, k: 3, W: 1y, z_screen: 2.5, z_confirm: 3.0, bh_q: 0.05, max_a: 10}
cohorts: LexForge releases × year; CaseLex publications × year; adjacent half-years merged
n_min_hard: 10; n_min_work: 30
placebo: {n: 200, criterion: hits <= 5%}
baseline_pop: snapshot of 63 agents at t₀, baseline_snapshot.csv, sha256 c2e7…8b1a [S-demo]
nu_status: applicable
tooling: cli.py run/selftest PASS; golden/nu/v1 MATCH [F f15/f21/f33]
```

Cohorts after merging [S-demo]: LexForge×2024 (n=52), CaseLex×2024 (n=31), commercial deployments×2024 (**n=8 < n_min_hard=10 → cohort honestly closed** [F stop rule]).

### 1.4 Measurement: top anomalous pairs

Screen z≥2.5 → 5 candidates (limit 10 not reached) [S-demo]:

```
K1. "contract draft" × "citation verifier"        obs=14 exp=3.6  z=3.9  cohorts: LexForge, CaseLex
K2. "clause cross-check" × "lawyer agent"         obs=11 exp=3.1  z=3.5  cohort: LexForge
K3. "obligation tracking" × "multilingual contract" obs=7 exp=2.4 z=2.8  cohort: LexForge
K4. "penalty calculator" × "lawsuit classifier"   obs=6  exp=1.8  z=2.7  cohort: CaseLex
K5. "cost breakdown" × "contract draft"           obs=5  exp=4.2  z=0.8  cohort: LexForge
```

After z_confirm=3.0 + BH q=0.05 [F thresholds]:

| # | Pair | Cohort | Obs | Exp | Enrich | z | BH | Verdict |
|---|---|---|---|---|---|---|---|---|
| K1a | draft×verifier | LexForge×2024 | 14 | 3.6 | 3.9× | 3.9 | ok | **over-represented** |
| K1b | draft×verifier | CaseLex×2024 | 9 | 2.2 | 4.1× | 3.4 | ok | **over-represented** |
| K2 | cross-check×agent | LexForge×2024 | 11 | 3.1 | 3.5× | 3.5 | fail(BH) | not confirmed |
| K3 | tracking×multilingual | LexForge×2024 | 7 | 2.4 | 2.9× | 2.8 | fail | not confirmed |
| K4 | penalty×lawsuits | CaseLex×2024 | 6 | 1.8 | 3.3× | 2.7 | fail | not confirmed |
| K5 | costs×draft | LexForge×2024 | 5 | 4.2 | 1.2× | 0.8 | — | refuted |

Success criterion: enrichment>1, z≥3.0, ≥2 cohorts [F a10-ngram] — met only for K1.

### 1.5 Three artifact checks

1. **Placebo control:** 200 random dictionary pairs outside client hypotheses → 4 hits (2.0%) ≤ 5% — the test is valid [F criterion; number S-demo]. Project quality anchor 0/200 [F f15] — 4/200 within noise, noted in the report.
2. **Permutation control:** 10,000 permutations of repertoires preserving cohort blocks → p_perm(K1a)=0.003, p_perm(K1b)=0.009 — consistent with the z-score [S-demo].
3. **Population flags:** share of hits from post-t₀ agents = 9% (<20%, no drift flag); max single-agent share in K1 hits = 21% (bearer flag at the boundary, set as "observed", disclosed in the report) [F a7-counter attack-5 patch; numbers S-demo].

Plus the mandatory K2 guard post-t₀: rank correlation 0.38 → OK. Lag zone clean (verified both ways).

### 1.6 Verdict [S-demo; frame F]

**"TOPIC OCCUPIED" — a dense core is confirmed.** The pair "contract draft × citation verifier" is over-represented in fixations of **two independent 2024 cohorts** against the random arrangement of the same dictionary, the same population and the same cohorts. Contract LLM routine with citation verification is no longer a rare combination but a forming standard cluster. This is **co-existence in agent repertoires**, not causality, not a quality assessment, and not a forecast [F disclaimer 1 + a5-tech: over-representation ≠ value].

Honest branches: K2–K4 not confirmed (3 of 5 candidates), K5 refuted — "everything is taken" would also be a lie [F disclaimer 5]. What is NOT proven: value, patentability, the future of the topic. Per project reference №16, the report states which segments look occupied in open data as of the data-vintage date — nothing more.

### 1.7 What the client received [S-demo]

- A 12-page report per the `templates/final_report_template.md` template: occupancy map, full candidate table (including failures), the "dense core" formulation and three "holes" with a "why the hole may be an artifact" block.
- Appendices: RR.yaml, dictionary.csv + sha256, t0_scan.csv, manifest.json, commands.txt, baseline_snapshot.csv.
- Upsell offer: white-space report on an adjacent class, 19 900 ₽ [G internal price list №9] — the client postponed the decision (demo outcome: upsell not converted, a normal outcome [S]).
- Net result for the client: the R&D plan was re-oriented from "draft + verifier" to the unconfirmed periphery (K3-class) **as a hypothesis**, not as a promise — client's own wording in the post-survey [V].

---

## Layer 2. Extension pass — data detail

### 2.1 Full dictionary map (unit classes) [S-demo]

| Class | Units | Share | Examples |
|---|---|---|---|
| agent roles | 41 | 21% | lawyer agent, paralegal agent, auditor agent |
| document operations | 52 | 26% | contract draft, clause cross-check, redline |
| verification/citation | 33 | 17% | citation verifier, footnote checker, precedent linker |
| integrations | 38 | 19% | CRM connector, e-mail tracking, court calendar |
| metrics/assessment | 24 | 12% | contract risk scoring, penalty calculator |
| other | 10 | 5% | residual n-grams |

Dictionary coverage: 89% of fixations have ≥1 unit (threshold ≥80% [G]) — G4.4 GO. Stop-list: 16 universals ({llm, agent, system, model, legal, law…}).

### 2.2 Cohorts and merging (full table) [S-demo]

| Cohort | Cells before merge | After merge | n | Status |
|---|---|---|---|---|
| LexForge×2024 | 4 (half-years) | 1 | 52 | OK |
| CaseLex×2024 | 4 | 1 | 31 | OK (lower edge of working range, MDE stated) |
| commercial deployments×2024 | 2 | 1 | **8** | **< n_min_hard=10 → honestly closed** |
| LexForge×2025 | 4 | 1 | 44 | OK (second W window; used in robustness) |

The closed cohort is not a loss but a result: the report line reads "commercial deployments: undetermined, n=8<10, the sample is too small for any conclusion" [F stop rule].

### 2.3 Half-year dynamics for K1 [S-demo]

| Period | obs | exp | enrich |
|---|---|---|---|
| 2024-H2 | 6 | 1.7 | 3.5× |
| 2025-H1 | 4 | 1.1 | 3.6× |
| 2025-H2 | 4 | 0.9 | 4.4× |

Stable enrichment across three consecutive windows — an argument against a "one-off spike" [S]. Careful wording: stability ≠ growth; no trend was claimed from three points.

### 2.4 Disambiguation and bearers

- Agents: CaseLex authors (disambiguation by ORCID-like ids, version D-v3) + LexForge maintainers (registry ids). Server-side disambiguation refresh frequency — **not confirmed** [F f20-analog; in the demo, a source limitation] — disclosed on p. 4 of the report.
- The closed sector is invisible: in-house legaltech systems do not publish releases — the entire report describes only the **open** part of the field [F internal legal framework: open sources only].
- Two-axis dating: dictionary by publication date ≤ 2023, cohorts by release year — declared before the run [F disclaimer 4].

### 2.5 Parameter sensitivity (robustness) [S-demo]

| Parameter change | Does K1 hold? |
|---|---|
| min_count 10 → 8 | yes (z 3.9 → 3.7) |
| max_ngram 3 → 2 | yes (z 3.9 → 3.4) |
| z_confirm 3.0 → 3.5 | yes (K1a, K1b remain) |
| W 1y → 2y (without lag zone in background — not allowed; option rejected) | — |

Every recalculation is a separate post_hoc RR, never mixed into the main verdict [F dictionary rule: post-run edits are forbidden].

---

## Layer 3. Extension pass — error and artifact analysis

### 3.1 What could have gone wrong (and what was caught) [S]

1. **A legal dictionary drags in universals:** "contract", "lawsuit", "court" occur everywhere and blur μ. Caught by the 16-universal stop-list at the freeze stage, before the reveal.
2. **Repository clones:** LexForge allows forks — 3 "agents" could be one project. Caught: fork families merged by parent id; 4 forks merged into 1 agent; population recalculated (63 → 61 agents); baseline re-frozen **before** the post-t₀ reveal.
3. **Release seasonality:** hackathons cause Q3 spikes. Caught by cohort blocks (year × channel): the block structure already includes the season [S].
4. **Cluster self-citation:** one active maintainer could have created all K1 hits. Bearer flag at 21% — on the boundary; set as "observed" in the report, with a family-neutral description (no personal data [F BOARD item 2]).
5. **CaseLex indexing lags:** preprints enter the registry with a lag of up to 60 days → part of 2025 fixations is invisible. Noted in limitations; not numerically compensated [not confirmed].
6. **Survivorship in "commercial deployments":** the channel only collects surviving deployments — hence the cohort is both small and biased. A second reason to close it [S].

### 3.2 Red team: attacks on this run and patches [F a7-counter; application S]

| Attack | Applicability to C01 | Patch (done?) |
|---|---|---|
| Goodhart selfing | The client could iterate the topic wording toward "free" — did not (one run) | pre-registration + no-repeat refusal [F] |
| t₀-scan fitting | t₀=2023 could be chosen post-hoc | full 2021–2024 scan published; t₀=2023 is not the best in the grid (best 2022, within noise) — honestly in the report [F patch a7-counter] |
| Attack №5 (population not frozen) | New agents 2024–2025 in the background | snapshot of 61 agents at t₀; new-agent hits in a separate block (9%) [F patch] |
| Atomization freedom | A different cut of units would give a different result | unpatchable DoF — disclosed as a limitation, not hidden [F a8-honest] |
| False legal semantics | "Occupied" ≠ "patent-clear" | disclaimers 1–6 verbatim [F §1.5 skeleton] |

### 3.3 Honest "not confirmed" items of this case (table) [S-demo]

| # | Statement | Status |
|---|---|---|
| 1 | Completeness of CaseLex/LexForge indexing | not confirmed |
| 2 | D-v3 disambiguation stability over a 2-year horizon | not confirmed |
| 3 | Presence of closed (in-house) systems | not confirmed; outside the audit frame |
| 4 | Value/demand for confirmed pairs | not measured by definition [F a5-tech] |
| 5 | Server disambiguation refresh frequency | not confirmed |
| 6 | Seasonal correction beyond block structure | not performed |

---

## Layer 4. Extension pass — the "what if" variant [S-demo, counterfactual]

### 4.1 What-if A: the client ordered express (4 900 ₽ [G] in the RU twin) instead of full

Express gives 1 page without the frozen-baseline appendix and edits [F README §3]. For C01 that would mean: K1 mentioned without permutation control and without the failure table. The client would most likely conclude "everything is taken, we leave" — while the full audit showed the K3-class periphery is unconfirmed in either direction [S]. Lesson: on "occupied" verdicts, express misinforms more than on "free" ones.

### 4.2 What-if B: a different dictionary cut (atomization by integrations)

If units = integrations only (38 items), the dictionary thins, n_min drops, 2 of 4 cohorts close, K1 loses its second cohort → verdict "not confirmed" instead of "occupied". This is not an "error" of the first cut: atomization is an unpatchable degree of freedom, and both results are honest within their own dictionaries [F a8-honest]. Practical takeaway for the client: ask which dictionary produced any third-party "occupancy analysis".

### 4.3 What-if C: t₀ = 2022 instead of 2023

Per t0_scan.csv at t₀=2022: dictionary 164 units, K1 remains a candidate but z=3.1 (one cohort; the second fails BH). The verdict would be "occupied, weaker". The chosen t₀=2023 is not the best in the grid — the main argument against suspicion of date-fitting [F patch a7-counter].

### 4.4 What would have changed in communication

With a "not confirmed" verdict (variant B), the letter would lean on disclaimer 5 ("not found is also a result") and brief question 16; with "occupied" (the fact) — on the dense-core map and the list of unverified holes. Both letters are pre-drafted in the chapter-8 template [G ch08].

---

## Layer 5. How to show the case to a buyer [S]

### 5.1 Resonance points

- For legaltech teams: "everyone builds the same thing — here is the table that shows it, with numbers and dates".
- For grant applications: the sources appendix convinces a reviewer better than a summary [S ch01 profile B].
- For patent bureaus: the demonstration of hash discipline and pre-registration — unlike a "list of articles" [S].

### 5.2 What must not be said about this case (honesty)

- "We proved the topic is occupied" — not allowed: what is shown is over-representation in open fixations of two cohorts as of the vintage date [F №16].
- "Our formula predicted this" — not allowed: v3 is not validated [F BOARD item 4].
- "A guarantee that you won't duplicate someone" — a forbidden formulation [F internal legal framework §3].
- The case must be positioned only as "demonstration, synthetic data" — verbatim, in every mention.

### Appendix: case mini-FAQ

1. **"Is the client real?"** No: the order card, dialogues and numbers are synthetic [S-demo]; the format and thresholds are the project's real reference rules [F].
2. **"Why z=3.0?"** The project's canonical confirmation threshold, fixed before the run [F RR params].
3. **"Why did 1 of 5 pairs confirm — isn't that few?"** A normal result: "all pairs are wonderful" is a red flag of fitting [S sample_report, lesson 2].
4. **"Can we get the same report for our topic?"** Yes — that is the product; the case shows the structure, not the content of your field.
5. **"What if your statistics are wrong?"** Placebo, permutations and BH are attached; the run is reproducible from commands.txt [F f21/f33].

---

## Appendix A. Full T-card of qualification [V]

```
T1 Dated stream: YES; LexForge (releases/commits, second-level dates, 2019–2026)
   + CaseLex (preprints with submission dates, 2018–2026); both open [V]
T2 Dictionary: extractable; units = system components (n-grams of titles/abstracts
   + module names); 198 units after freeze [V]
T3 Agents: CaseLex authors (ORCID-like disambiguation, version D-v3) +
   LexForge maintainers (registry ids); separability medium [V]
T4 Population: ~112 post-t₀ fixations, 61 agents (after fork-family merging);
   cohorts 31–52 → working range reached in 2 cohorts, third closed [V]
T5 Chance: hypergeometric over cohort blocks + permutation control [V]
T6 Regime: P→R (young stream: t₀=2023 + lag zone leave ~2 years of observation) [G-estimate]
T7 Flags: young stream (test power moderate); survivorship risk low
   (the open-source channel does not filter by success) [S]
Qualification verdict: AUDIT POSSIBLE (full, P→R regime with retro-disclosure) [V]
```

## Appendix B. Economics of hours (internal accounting, [S-demo])

| Stage | Hours | Comment |
|---|---|---|
| Interview + brief | 1.5 | incl. removal of the "guarantee of outrunning" flag |
| Qualification (T-card) | 2.0 | channel pre-census |
| t₀ freeze + RR | 3.0 | t₀-scan 2021–2024 |
| Dictionary + sha256 | 6.0 | manual top-20 check |
| Baseline + cohorts | 4.5 | fork merging re-verified |
| Run + screen | 3.0 | cli.py, seed in commands.txt |
| Checks (BH, placebo, permutations) | 3.5 | |
| 12-page report | 8.0 | |
| QA + summary↔body cross-check | 2.5 | grep of forbidden formulations |
| Total | 34.0 | ≈ rate 750 ₽/h → frame cost [G ch01] |

Actual duration: 6 working days (full-audit reference range: 5–7 days [F internal price list №7]).

## Appendix C. Vintage and manifest [V]

```
manifest.json:
  source: lexforge-dump-20261122.tar.gz   sha256 a17e…3d92
  source: caselex-export-20261122.csv     sha256 4c08…b6f1
  snapshot_id: SNAP-9034
  vintage_date: 2026-11-22
  dictionary_sha256: 9a1d…f03c
  baseline_snapshot_sha256: c2e7…8b1a
  commands.txt: python 3.11.7, cli.py 1.4.2, seed=20261122
```

The dump catalog is read-only after snapshot_id assignment [S RR/A2].

## Appendix D. Chapter-8 QA checklist (before sending) [S-demo]

- [x] Summary ↔ tables ↔ appendices: all numbers cross-checked pairwise
- [x] Disclaimers 1–6 inserted verbatim, unedited [F §1.5 skeleton]
- [x] Forbidden formulations: grep "guarantee", "the only", "100%", "predict" — clean
- [x] All "not confirmed" items listed in one section (6 items)
- [x] Failed candidates present in the table with numbers [F §1.3 skeleton]
- [x] K1 bearer flag disclosed in two places (results + limitations)
- [x] t0-scan published in full, including "inconvenient" rows
- [x] RR content_hash matches the manifest
- [x] STATUS line present
- [x] No personal data [F BOARD item 2]

## Appendix E. Revision journal (traces of two mandatory cycles)

**Revision 1 — the skeptical buyer's eyes [S]:**
1. The first verdict read like a sentence ("occupied, leave") — an explicit map of the unverified K3-class periphery was added, plus the caveat that an occupied core ≠ the whole field.
2. Bearer 21% was a one-liner — promoted to a full block with robustness: a lawyer-buyer first looks for "who actually made this".
3. "What the client received" was a list of artifacts — the actual client decision outcome (re-orientation as a hypothesis) was added, because a buyer cares about the result, not files.
4. "The market is waiting" was removed — unsupported by anything [the revision caught an unverifiable claim].

**Revision 2 — the honesty editor's eyes [S]:**
1. Labeling checked: all synthetic numbers carry [S-demo]/[V]; project-reference citations — [F]. Three places with unlabeled z-values fixed.
2. Checked that "guarantee" appears only in negative contexts (forbidden lists, disclaimers).
3. Cross-check with project reference №16: the verdict is phrased as "the state of open fixations", not "a verdict on market occupancy".
4. Cross-check with disclaimer 1: no hint anywhere in the body that the audit validates formula v3.

## Appendix F. Acceptance mini-dialogue [V]

> **Client:** So you are saying the "draft + verifier" pair is already mainstream?
> **Auditor:** More precisely: it is over-represented in the fixations of two open 2024 cohorts against the random arrangement of the same dictionary and population. That is co-existence in repertoires, not a quality assessment of anyone's products.
> **Client:** Why should I trust your numbers?
> **Auditor:** Don't trust — verify: a manifest with hashes, a dictionary with sha256, run commands and the seed are attached. The run is reproducible on your vintage.
> **Client:** And if I want a different dictionary cut?
> **Auditor:** That is a separate order with a new freeze — and an honest caveat: dictionary atomization is a degree of freedom the protocol cannot eliminate, only disclose.

## Appendix G. Case glossary [S]

- **Citation verifier** — a component that cross-checks text claims against sources; a ν-candidate in the dictionary.
- **Redline** — collaborative contract editing; a unit of the "document operations" class.
- **Fork family** — a group of repositories with a common parent; merged into one agent before the freeze.
- **Two-axis dating** — dictionary by publication date ≤ t₀, cohorts by release year; declared before the run [F disclaimer 4].

## Appendix H. What this case does NOT prove [S]

1. That the "draft × verifier" link is of high quality or in market demand — value is not measured [F a5-tech].
2. That the K3-class periphery is free — deficit was not tested; that is a different test.
3. That the open field reflects closed corporate development — it is invisible by the frame.
4. That the result will hold on the next vintage — outside the observation window.
5. No legal conclusions about patentability — see a patent attorney [F internal legal framework].

## Appendix I. Dictionary stop-list and synonym policy [S-demo]

Stop-list (16 universals, frozen with the dictionary): llm, agent, system, model, legal, law, contract, document, ai, automation, workflow, tool, assistant, software, platform, service.

Synonym policy:
1. Merging by exact lemma only; morphological variants are one unit.
2. Semantic synonyms ("jurist-agent" vs "lawyer agent") — merged only if both forms occur in one fixation as interchangeable; the decision is recorded in the journal.
3. English and Russian parallel terms are separate units; no cross-language merging was performed (not confirmed).

Granularity: n-grams up to 3 words; longer stable phrases are cut into components manually with a decision journal — part of the unpatchable atomization DoF [F a8-honest].

## Appendix J. Cross-check with the project reference

| project reference file | What the case took from it |
|---|---|
| NOTES.md (a8-procedure) | 5-step procedure, P→R regime |
| NOTES.md (a7-counter) | attacks №1 (Goodhart), №5 (population), t₀-scan patch |
| internal reference §1.5 | disclaimers 1–6 verbatim |
| internal price list.md | prices, prepayment, upsell tariff |
| internal rule №16 | verdict wording "per open data" |
| auditproduct/methodology ch01–ch08 | gates G1–G8, scripts, QA |
| r3_licenses_fast.md | the "data as is" frame, source attribution [V-analog] |

## Appendix K. Typical objections to this case [S]

1. **"Legaltech is too noisy a topic, your dictionary understands nothing."** — The dictionary is component-based (6 classes, 198 units), the stop-list removed universals; coverage 89%. It does not claim to catch meanings — it measures fixations.
2. **"z=3.9 — isn't that a random chance, are you sure?"** — The threshold 3.0 is the project reference, fixed before the run; plus permutation p=0.003 and two cohorts.
3. **"Then why your report, if everyone can see the field is noisy?"** — "See" is a feeling; the report gives dates, hashes and criteria that can be re-checked.
4. **"Do the same for 1 500 ₽."** — Gig-1 "preliminary scan" exists but is a different product (3–4 pages, no frozen baseline) [F №1]; not "the same, cheaper".
5. **"Why didn't bearer 21% overturn the verdict?"** — The flag is a refinement, not a reversal: even after excluding the largest agent K1 holds in one cohort, and both lines are reflected.

## Appendix L. Portability checklist for a real order [S]

- [ ] Agree the dictionary axes with the client's decision (not with build convenience)
- [ ] Check both channels for openness BEFORE the offer (pre-census)
- [ ] Fix the t₀ rule and the scan before the reveal
- [ ] Promise neither "freedom" nor "occupancy" outside the project reference №16 wording
- [ ] Pre-draft both outcome letters (occupied / not found) [G ch08]

## Appendix M. Order chronology [S-demo]

| Date | Event |
|---|---|
| 2026-11-28 | inbound request, §1.3 script |
| 2026-11-29 | 45-min interview; "outrunning guarantee" flag removed; protocol recorded |
| 2026-11-30 | offer + brief; 50% prepayment; G1.1–G1.4 GO |
| 2026-12-01 | LexForge+CaseLex vintage; manifest; snapshot SNAP-9034 |
| 2026-12-01–02 | t₀-scan 2021–2024; RR-2026-legtech-01 frozen |
| 2026-12-02–03 | dictionary 198 units; sha256; top-20 agreed with the client |
| 2026-12-03 | baseline: 61-agent snapshot; fork merging; cohorts |
| 2026-12-04 | run: 5 candidates; screen table |
| 2026-12-05 | checks: BH, placebo 4/200, permutations, bearer 21% |
| 2026-12-07–09 | 12-page report assembled |
| 2026-12-09 | QA checklist; revisions 1–2; sent |
| 2026-12-16 | acceptance (silence = accepted [G internal legal framework §1.6]); 50% post-payment |
| 2026-12-17 | upsell offer sent; outcome: paused [V] |

## Appendix N. Deliverable package contents [S-demo]

```
deliverable_RR-2026-legtech-01/
  report.pdf                 12 pages                    ✓
  summary_board.pdf          1 page for management        ✓
  RR.yaml                    content_hash 4e11…72bb      ✓
  dictionary.csv + .sha256   198 units                   ✓
  t0_scan.csv                grid 2021–2024              ✓
  baseline_snapshot.csv      61 agents                   ✓
  manifest.json              QA-verified                 ✓
  commands.txt               versions + seed             ✓
  STATUS.txt                 STATUS: DONE
```

STATUS: DONE
