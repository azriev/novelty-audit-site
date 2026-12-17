# Case C06 — "Audio AI": novelty audit of a research direction

Package: "Research-direction audit" (`auditproduct/`). File: `cases/c06.md` (RU source) → EN twin `site_en_pack2/en_pages2/c06_en.md`. Case date: 2026-12-17. EN wave 2.

> **CASE DISCLAIMER (mandatory).** Demonstration case: the client, sources, all numbers, hashes and dates are **synthetic** ([S-demo]/[V]). Format of a deliverable, not the result of a real order. The product has zero real paid cases [S, r4]. Coincidences are accidental.

Label legend: [F] = confirmed in-project, [S] = judgement, [G] = hypothesis/assumption, [V] = fictional training fact, [S-demo] = synthetic demonstration number.

---

## Layer 1. First variant of the audit (base run)

### 1.1 Client brief [V]

```
Order: AUD-2026-033 (demo)
Client: a 3-person startup, podcast-production tools (anonymous)
Profile: V (a product team before a seed round)
Format: express audit 4 900 ₽ [G internal price list №6; EN twin ≈ $59 [G]] with an upgrade to full at the checking stage
Order date: 2026-11-16; start: 2026-11-18
```

- **Client's verbatim request:** "We build AI mastering for podcasts: speech cleanup, normalization, adaptive equalizer. An investor will ask: how are you not the same as what exists? We want a map."
- **Working formulation (agreed):** "Generative and analytical components in speech processing for podcast production: over-representation of component combinations against a frozen chance baseline in open post-t₀ fixations."
- **Client decision:** an investor pitch + the choice of an MVP module.
- **Dated stream:** releases of open-source audio tools AudioForge [V] (2019–2026) + preprints SonarPreprint [V] (2017–2026).
- **Red flags:** the client asked to "compare us with five competitors by features" — outside the subject (not a product benchmark); agreed to remove, the feature comparison was done by their own team [S].
- Gates G1.1–G1.4: **GO** [S-demo].

### 1.2 Atom map (dictionary)

Units = components: pipeline stage (cleanup / mixing / mastering / metadata) × mechanic (generation / classification / retrieval) × target format (speech / music / ambience) [S-demo]. Dictionary from fixations dated ≤ t₀: **178 units** (a smaller dictionary: a narrow field), min_count=8 (the reduction was agreed in the RR before the run, because the pre-census showed rare units [S-demo]), max_ngram=3, sha256 `6d40…b1f7`. t₀ = 2023 (F2; the year of mass generative-audio releases; scan 2021–2024).

Top-10 atoms pre-t₀:

| # | Atom | pre-t₀ frequency | Agents | Class |
|---|---|---|---|---|
| 1 | voice/background separation | 44 | 14 | μ-high |
| 2 | neural denoising | 39 | 12 | μ-high |
| 3 | text-to-speech | 36 | 11 | μ-high |
| 4 | transcript timing | 30 | 9 | μ-high |
| 5 | mastering presets | 19 | 7 | ν-candidate |
| 6 | breath editor | 16 | 6 | ν-candidate |
| 7 | multi-voice diarization | 14 | 5 | μ-high |
| 8 | adaptive loudness control | 12 | 4 | ν-candidate |
| 9 | ambience background generator | 11 | 4 | ν-candidate |
| 10 | sponsor-insert labeling | 10 | 3 | ν-candidate |

K2 guard: μ/ν rank correlation 0.44 → OK [S-demo].

### 1.3 Frozen baseline (RR summary) [V; mechanics F]

```yaml
RR-id: RR-2026-audio-01
status: pre_registered
t0: 2023 (F2); t0-scan: grid 2021–2024, published
lag_zone: [2023-H2, 2024-H1] — excluded
dictionary: 178 units; min_count 8 (the reduction fixed before the post-t₀ reveal); sha256 6d40…b1f7
measures: {mu: co-occurrence, nu: complement-deficit}
params: {m: 3, k: 3, W: 1y, z_screen: 2.5, z_confirm: 3.0, bh_q: 0.05, max_a: 10}
cohorts: AudioForge × year; SonarPreprint × year; adjacent half-years merged
n_min_hard: 10; n_min_work: 30
placebo: {n: 200, criterion: <= 5%}
baseline_pop: snapshot of 49 agents at t₀; sha256 a77c…09d3
nu_status: applicable
tooling: cli.py PASS; golden/nu/v1 MATCH [F f15/f21/f33]
```

Cohorts [S-demo]: AudioForge×2024 (n=33), SonarPreprint×2024 (n=26 — below the working range of 30–50, MDE stated; kept by the RR agreement, since closing it would have left a single cohort [S]).

### 1.4 Measurement: top anomalous pairs

Screen z≥2.5 → 4 candidates [S-demo]:

```
K1. "mastering presets" × "ambience background generator"   obs=8 exp=2.6  z=3.1  cohort: AudioForge
K2. "breath editor" × "adaptive loudness"                   obs=7 exp=2.2  z=2.9  cohort: AudioForge
K3. "voice/background separation" × "mastering presets"     obs=6 exp=2.0  z=2.8  cohort: SonarPreprint
K4. "insert labeling" × "transcript timing"                 obs=5 exp=4.4  z=0.5  cohort: AudioForge
```

After z=3.0 + BH q=0.05:

| # | Pair | Cohort | Obs | Exp | Enrich | z | BH | Verdict |
|---|---|---|---|---|---|---|---|---|
| K1 | mastering×bg-generator | AudioForge×2024 | 8 | 2.6 | 3.1× | 3.1 | fail (one cohort + BH) | **not confirmed** |
| K2 | breath×loudness | AudioForge×2024 | 7 | 2.2 | 3.2× | 2.9 | fail | not confirmed |
| K3 | voice/bgd×mastering | SonarPreprint×2024 | 6 | 2.0 | 3.0× | 2.8 | fail | not confirmed |
| K4 | inserts×timing | AudioForge×2024 | 5 | 4.4 | 1.1× | 0.5 | — | refuted |

### 1.5 Three artifact checks

1. **Placebo:** 200 pairs → 3 hits (1.5%) ≤ 5% [S-demo] — valid.
2. **Permutation control:** p_perm(K1)=0.012 — above the typical values of other cases: even before BH the signal is weak [S-demo].
3. **Flags + power:** drift 18% (<20%, at the boundary — noted); bearer 22% in K1 (one maintainer) — bearer flag set; critically: **the test power is low** (cohorts 33/26 < the working range) — the report honestly says: "not confirmed" here means "too little data for any confident conclusion", not "clean" [S; n_min_work 30–50 F NOTES].

### 1.6 Verdict [S-demo; frame F]

**"NOT FOUND (low power)".** No pair passed z≥3.0 + BH + ≥2 cohorts. The honest interpretation: open audio-AI fixations do not form over-represented bundles in the testable window — the field is either genuinely sparse, or the window/dictionary are too small to see it [S]. For the investor pitch this means: the map gives no "everyone has already done it" argument and no "it's empty" argument — it gives the state of open sources as of a date [F №16].

Symmetry of the result: "not found" was fixed before the run as a valid outcome (brief question 16), and the client was accepted with that expectation [S ch01 §1.5].

### 1.7 What the client received [S-demo]

- A 4-page express report +, after the upgrade (the client paid the difference to full [G internal price list]) — 12 pages with a power table and MDE.
- A list of "what is needed for the next run to be decisive": +2 half-years of observation, an expanded metadata dictionary, a second carrier (podcast-platform APIs) — as a plan, not as a promise of a result [S].
- Appendices: RR.yaml, dictionary, t0_scan, manifest, commands, baseline_snapshot.
- Upsell white-space 19 900 ₽ [G; EN twin ≈ $249 [G]] — declined; the client took the plan of a re-run in 2 quarters [V].

---

## Layer 2. Extension pass — data detail

### 2.1 Full dictionary map [S-demo]

| Class | Units | Share | Examples |
|---|---|---|---|
| pipeline stages | 54 | 30% | cleanup, mixing, mastering, metadata |
| mechanics | 47 | 26% | generation, classification, retrieval, diarization |
| target formats | 33 | 19% | speech, music, ambience, multi-voice |
| platform integrations | 26 | 15% | RSS pipeline, hosting connector |
| quality metrics | 12 | 7% | SNR proxy, loudness standards |
| other | 6 | 3% | residuals |

Coverage 84% — G4.4 GO (at the lower bound: a narrow field). Stop-list: 12 universals ({audio, ai, model, podcast…}).

### 2.2 Cohorts and the power problem [S-demo]

| Cohort | n | Status |
|---|---|---|
| AudioForge×2024 | 33 | OK, the lower bound of the working range |
| SonarPreprint×2024 | 26 | below the working 30–50; kept by the RR, MDE stated |
| SonarPreprint×2025 | 19 | < n_min_work but ≥ n_min_hard; a secondary window, not part of the verdict |
| commercial plugins×2024 | **5** | **< n_min_hard → closed** |

Closing the commercial cohort is the case's main limiter: that is exactly where "occupancy" lives, and it is invisible [S].

### 2.3 K1 dynamics by half-years [S-demo]

| Period | obs | exp | enrich |
|---|---|---|---|
| 2024-H2 | 5 | 1.6 | 3.1× |
| 2025-H1 | 3 | 1.1 | 2.7× |

Two points are not enough even for "stability" — the report gives the table without interpretation [S].

### 2.4 Dictionary rarity and min_count=8 [S-demo]

- Pre-census (before the freeze): at min_count=10 the dictionary is 131 units, coverage 78% < the 80% threshold — gate G4.4 would have failed.
- The decision was fixed in the RR **before** the post-t₀ reveal: min_count=8 → 178 units, coverage 84%.
- This is a legitimate pre-run setting (not fitting): the criterion was coverage, not the result [S; it demonstrates the "post-run dictionary edits are forbidden" rule from the other side].

### 2.5 Carriers and their blind spots [S-demo]

- AudioForge: open tools — the DIY segment is visible; commercial DAW plugins are invisible.
- SonarPreprint: academic speech — industry blogs/conferences are outside.
- Podcast platforms (the most relevant carrier) — closed metrics; included only as a "future carrier" in the plan [S].

---

## Layer 3. Extension pass — error and artifact analysis

### 3.1 What could have gone wrong [S]

1. **The case's main trap — reading "not confirmed" as "free".** The report has a separate page "the difference between not-confirmed and deficit": at n=33/26 the test is simply weak [S]. This is the most common reader error for reports of this class.
2. **A narrow dictionary:** 178 units — the lower limit of applicability; a smaller dictionary would have collapsed the cohorts. A dictionary threshold (≥150 units [G]) is proposed as a rule of thumb for future cases — not confirmed.
3. **One maintainer in K1:** the open-source audio scene is concentrated; bearer 22% — the flag is set.
4. **Platform dependence:** AudioForge releases depend on hosting policy (repo takedowns) — the vintage is fixed, but reproducibility depends on the platform's life [S].
5. **The client's "green light" expectation:** the investor wanted "a free niche". The report gave the state of the field; the client built the pitch strategy [S].
6. **The Goodhart risk of a pitch:** if the team rewrites the positioning around the metric and repeats the run until a "beautiful" result — an open contour; warned in writing [F a7-counter].

### 3.2 Red team of the case [F a7-counter; application S]

| Attack | Applicability | Patch |
|---|---|---|
| t₀-scan fitting | an earlier t₀ would have widened the window | the scan is published; at t₀=2022 the cohorts are 24/19 — worse power, the verdict does not change [S-demo] |
| Attack №5 | new maintainers 2024+ | snapshot of 49 agents; drift 18% at the boundary, flagged [F patch] |
| Selling a weak result as "free" | commercial pressure | an explicit "not-confirmed ≠ deficit" page [S] |
| min_count fitting | the threshold reduction could have been post-hoc | fixed in the RR before the reveal + the pre-census in the appendix [S] |

### 3.3 "Not confirmed" items of the case [S-demo]

| # | Statement | Status |
|---|---|---|
| 1 | Occupancy of the commercial segment | invisible (cohort closed) |
| 2 | The test power is sufficient | no — stated directly; MDE: only effects ≥3.5× are detectable [S-demo] |
| 3 | Completeness of AudioForge/SonarPreprint | not confirmed |
| 4 | The dictionary threshold ≥150 as a rule | not confirmed (a proposal) |
| 5 | Dynamics after 2025 | outside the vintage |

---

## Layer 4. Extension pass — the "what if" variant [S-demo, counterfactual]

### 4.1 What-if A: the client stayed on express (no upgrade)

4 pages without the power table: K1 would have looked "almost confirmed" (z=3.1 before BH), and the startup would have built the pitch on "mastering is unoccupied". The upgrade to full (the difference paid) turned a misleading fragment into an honest map. Demonstration: express suits a "first impression", not decisions with capital [S].

### 4.2 What-if B: wait 2 quarters and re-run

The 2025-H2/2026-H1 cohorts would have added ~30 fixations [V-estimate]; the power would approach the working range, and K1 would get its chance of honest confirmation or refutation. That is the client's plan; the result of the new run is predicted by no one [F BOARD item 4].

### 4.3 What-if C: add a platform carrier (podcast-hosting APIs)

A "platform integrations" cohort would appear — but access to dated fixations (integration releases) is closed at most hostings. The audit honestly waits for the source to open; closed data are not accepted [F internal legal framework §3]. The counterfactual shows the applicability boundary of the method: K3 requires an open dated stream [F NOTES a8-procedure].

### 4.4 What would have changed in the client's pitch

Given the same "not found", a pitch built on "we are the first" was replaced with "we show a verifiable fixation of the field's state as of a date" — weaker sounding, but checkable [S]. The client chose the second formulation (demo outcome) [V].

---

## Layer 5. How to show the case to a buyer [S]

### 5.1 Resonance points

- Startups before seed: "the investor will check us anyway — let's hand them a checkable map".
- Investors: the case teaches to distinguish "not confirmed" from "free" — a rare honesty in pitch materials.
- Audio/AI communities: a demonstration of power-awareness (MDE) — a level of statistical culture that distinguishes the product.

### 5.2 What must not be said

- "The niche is free" — not allowed at incomplete power [S]; only "over-representation was not found in the open fixations of the window" is allowed.
- "We'll give a decisive conclusion in 2 quarters" — a result cannot be promised; a procedure can [F BOARD item 4].
- "A guarantee of investor interest" — outside the subject and a forbidden formulation [F internal legal framework §3].

### Appendix: case mini-FAQ

1. **"Why didn't you wait for the data and give an answer?"** The client arrived with a pitch deadline; the audit worked on the available vintage and honestly named its power [S].
2. **"What is MDE?"** The minimal detectable effect: below 3.5× enrichment the test in this sample sees nothing [S-demo].
3. **"Maybe you lowered the dictionary?"** min_count=8 was fixed before the reveal with a coverage rationale; any different setting requires a new RR [F freeze rule].
4. **"Why didn't you buy the platforms' data?"** Closed data are not accepted — a principled frame [F internal legal framework §3].
5. **"Do you really have zero paid cases?"** Yes; the demo portfolio is 12 synthetic cases, and this is stated in every file [S r4].

---

## Appendix A. Full T-card of qualification [V]

```
T1 Dated stream: YES; AudioForge (releases of open-source audio tools,
   2019–2026) + SonarPreprint (preprints 2017–2026); open [V]
T2 Dictionary: extractable; units = stage × mechanic × format; 178 units
   (min_count 8 fixed in the RR before the reveal, pre-census in the appendix) [V]
T3 Agents: maintainers + preprint authors; a concentrated scene —
   high bearer risk [V]
T4 Population: ~59 post-t₀ fixations, 49 agents; cohorts 26–33 — BELOW the
   working range of 30–50 [V]
T5 Chance: hypergeometric + permutation control [V]
T6 Regime: P→R [G-estimate]
T7 Flags: SMALL dictionary; low power; the commercial segment invisible;
   drift 18% at the boundary [S]
Qualification verdict: AUDIT POSSIBLE, but with a pre-declared weak power;
   the client was warned in writing before the start [V]
```

Note: unlike c09, here the cohorts passed n_min_hard=10, so the cohort gate was passed — what failed was the power level, and that was disclosed rather than stopping the run [S].

## Appendix B. Economics of hours (internal accounting, [S-demo])

| Stage | Hours | Comment |
|---|---|---|
| Interview + brief | 1.5 | declining the competitor feature-comparison |
| Qualification | 1.5 | the pre-census revealed unit rarity |
| Freeze + RR | 2.5 | the min_count=8 decision documented |
| Dictionary | 5.0 | |
| Baseline | 3.0 | |
| Run + screen | 2.0 | only 4 candidates |
| Checks | 3.0 | + the MDE calculation |
| Express report, 4 pp. | 3.0 | |
| Upgrade to the full 12 pp. | 5.5 | paid by the client [G internal price list] |
| QA | 1.5 | |
| Total | 28.5 | timeline 4 working days (express 3 + upgrade) [G] |

## Appendix C. Vintage and manifest [V]

```
manifest.json:
  source: audioforge-releases-20261120.jsonl  sha256 c31d…9e58
  source: sonarpreprint-export-20261120.csv   sha256 6f2a…b704
  snapshot_id: SNAP-8996
  vintage_date: 2026-11-20
  dictionary_sha256: 6d40…b1f7
  baseline_snapshot_sha256: a77c…09d3
  commands.txt: python 3.11.7, cli.py 1.4.2, seed=20261120
```

## Appendix D. Chapter-8 QA checklist [S-demo]

- [x] Summary ↔ body ↔ appendices
- [x] Disclaimers 1–6 verbatim
- [x] grep of forbidden formulations — clean
- [x] The "not-confirmed ≠ deficit" page present and highlighted
- [x] MDE stated in the summary, not only in the appendix
- [x] The two-point dynamics — without interpretation (checked)
- [x] "Not confirmed" — 5 items
- [x] No personal data

## Appendix E. Revision journal

**Revision 1 — the skeptical buyer's eyes [S]:**
1. The investor reads the summary — MDE and the phrase "the test in this sample sees only effects ≥3.5×" were moved into it; before the revision it was on p. 6, and the summary looked like "all clean".
2. The client's plan "a repeat in 2 quarters" was a wish — reformulated as decisiveness conditions (what must appear in the data), without a promise of a result.
3. The word "free niche" was removed from the client-letter draft — caught by the revision as a forbidden interpretation.

**Revision 2 — the honesty editor's eyes [S]:**
1. Labeling: 3 places fixed ([S-demo] on obs/exp).
2. The two-point K1 table: the word "trend" removed, only numbers left.
3. RR check: min_count=8 is indeed fixed in the RR before the reveal; the pre-census is attached — otherwise it would have been fitting.
4. Disclaimer 5 present; the verdict wording cross-checked with project reference №16.

## Appendix F. Acceptance mini-dialogue [V]

> **Client:** So you don't know whether the niche is occupied?
> **Auditor:** More precisely: the open data of this window allow asserting neither occupancy nor emptiness — and the report shows why (power, MDE, the invisible commercial segment).
> **Client:** That's a weak answer for a pitch.
> **Auditor:** Weak for a pitch, strong for survival: a competing pitch with "we are the first" dies at the investor's first check. Your version is verifiable.

## Appendix G. Case glossary [S]

- **Diarization** — separating speech by speakers; a μ-high atom.
- **MDE** — the minimal detectable effect; here ≥3.5× [S-demo].
- **Pioneer scene** — the concentration of activity among a few maintainers; the source of the bearer flag.
- **Decisiveness conditions** — the list of what must appear in the data for a decisive run.

## Appendix H. What this case does NOT prove [S]

1. The freeness of the niche — the power does not allow it.
2. The occupancy of the commercial segment — invisible.
3. A forecast of the re-run's success.
4. The value of any component bundles.
5. Investor interest — outside the subject.

## Appendix I. Dictionary stop-list and synonym policy [S-demo]

Stop-list (12 universals): audio, sound, ai, model, neural, dsp, filter, signal, plugin, tool, engine, framework.

Synonym policy:
1. Merging by exact lemma; "mastering"/"мастеринг" — parallel units.
2. Names of specific DAWs and hostings are not units (bearer hygiene).
3. Jargon ("чистка"/cleanup) — kept as a unit at ≥min_count occurrences; unstable slang dropped in the pre-census.

Granularity: 178 units — the lower limit of applicability; the rule "dictionary ≥150" is proposed as an empirical guide, not confirmed [S]. The min_count reduction to 8 was fixed in the RR BEFORE the post-t₀ reveal with a coverage rationale — a legitimate setting, unlike post-hoc edits [S].

## Appendix J. Cross-check with the project reference

| project reference file | What the case took from it |
|---|---|
| NOTES.md (a8-procedure) | the 5-step procedure |
| NOTES.md (a7-nmin) | n_min_work 30–50, honest power |
| internal reference §1.5 | disclaimers 1–6 |
| internal price list №6 | express 4 900 ₽ [G] and its honest cuts |
| internal rule №16 | "not-confirmed ≠ deficit" |
| internal legal framework §3 | the refusal of closed platform data |
| auditproduct/methodology ch06 | the MDE calculation |

## Appendix K. Typical objections to this case [S]

1. **"You took the money and gave no answer."** — We gave an answer with documented power: "not confirmed" is a result, not the absence of one [F disclaimer 5].
2. **"Why didn't you wait for the data?"** — The client's pitch deadline; the decisiveness conditions were handed over, and a re-run is possible at any time.
3. **"Would min_count=10 have given a different result?"** — The dictionary would have been 131 units at 78% coverage < the threshold — gate G4.4 would have failed; a pre-reveal setting is legitimate, a post-reveal one is not [S].
4. **"Startups are not your audience; they need marketing."** — The audit does not replace marketing; it protects the pitch from checkable errors [S].
5. **"Expensive for 4 candidates."** — There are few candidates because of the field's narrowness, not laziness: each got 3 checks + MDE.

## Appendix L. Portability checklist for a real order [S]

- [ ] Pre-census BEFORE the offer: carriers, dictionary, and power
- [ ] Warn in writing about low power before the start
- [ ] Put MDE in the summary; do not hide it in the appendix
- [ ] Distinguish "not-confirmed" and "deficit" in every paragraph
- [ ] Formulate "decisiveness conditions" instead of promising re-runs

## Appendix M. Order chronology [S-demo]

| Date | Event |
|---|---|
| 2026-11-16 | the startup's inbound request; the feature comparison declined |
| 2026-11-17 | interview; written warning about low power |
| 2026-11-18 | offer (express); 50% prepayment; SNAP-8996 |
| 2026-11-19 | pre-census; the min_count=8 decision in the RR; t₀-scan |
| 2026-11-20 | dictionary of 178 units; baseline of 49 agents |
| 2026-11-23 | run: 4 candidates; the MDE calculation |
| 2026-11-24 | checks: BH, placebo 3/200, bearer 22% |
| 2026-11-25 | the 4-page express report sent |
| 2026-11-26 | the client pays the upgrade to full [G] |
| 2026-11-27–28 | the full 12-page report; revisions; QA |
| 2026-12-02 | acceptance; the re-run plan handed over [V] |

## Appendix N. Deliverable package contents [S-demo]

```
deliverable_RR-2026-audio-01/
  report_express.pdf         4 pages (stage 1)                    ✓
  report_full.pdf            12 pages (stage 2, upgrade)          ✓
  readiness_conditions.pdf   decisiveness conditions for a repeat ✓
  RR.yaml                    content_hash d14b…88e2               ✓
  dictionary.csv + .sha256   178 units                            ✓
  t0_scan.csv                grid 2021–2024                       ✓
  baseline_snapshot.csv      49 agents                            ✓
  manifest.json              QA-verified                          ✓
  commands.txt               versions + seed                      ✓
  STATUS.txt                 STATUS: DONE
```

STATUS: DONE
