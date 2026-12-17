# docs_en/ — The "Open Methodology" Documentation Portal (English edition)

**The frozen chance-baseline method. Twelve documentation pages, natively written in English.**
Date: 2026-12-17. Zone: `research/alien-monetize/docs_en/` only. No commits.

This is the English sibling of the Russian portal in `research/alien-monetize/docs/`.
It is **not a literal translation**: the material is repackaged for a reader whose
reference points are USPTO bulk data, ClinicalTrials.gov preregistration culture,
the replication-crisis literature, and open-science norms. The factual layer
(every [F]-number) is identical to the shared corpus; the framing, examples, and
phrasing are native to this edition.

> ## The portal's honest disclaimer (carried verbatim-in-meaning on every page)
>
> The method described here is a **measuring heuristic, not a predictor**. It was
> assembled while dissecting one replicable piece of work (arXiv:2603.01092,
> analyzed in public through ten red-team cycles). It can **measure** whether a
> combination of ideas is over-represented or under-represented (deficient)
> against a calculated random expectation. It **cannot** tell you whether an
> under-occupied topic will "take off". Formula v3 is **not validated as a
> predictor** — predictions are never made or sold [F, the analysis's stated
> position]. The method's honest status is "a scheme with a ready protocol":
> the protocol is written down; a full external validation run on new domain
> data has not been performed [C]. Tagging across the whole portal: **[F]** —
> verified fact (source named); **[C]** — constructed example or illustrative
> calculation; **[J]** — judgment or hypothesis; **"not verified"** — checked
> by nobody, said so out loud.

---

## Portal map

| # | File | Title | Audience | Core of the page |
|---|---|---|---|---|
| 1 | [d01.md](d01.md) | The frozen baseline in plain words | everyone | definition, the four freezes, an O/E worked example, the golden FAIL, five myths |
| 2 | [d02.md](d02.md) | Idea atoms | everyone | atom definition, four acceptance criteria, a patent-claim dissection, LLM traps, atomization errors |
| 3 | [d03.md](d03.md) | The coherence measure | advanced | μ = O/E, z-scores, the sentinel pair, C(S) and the 42.8M model [F], why μ+ν merge fails (0.445/0.950), Uzzi/β |
| 4 | [d04.md](d04.md) | The availability deficit | advanced | ν = E/(O+1) [C], the two-tower model and 39,791 repertoires [F], the Swanson/Sourati sign inversion, three states + the grave |
| 5 | [d05.md](d05.md) | The 5-step protocol (with commands) | practitioners | QUALIFY → FREEZE → MEASURE → CHECK → VERDICT; commands, manifest template, run checklist |
| 6 | [d06.md](d06.md) | Freezing and hashes | practitioners | the four frozen objects, t₀ and its external basis, SHA-256, the manifest, six freeze errors, retro mode |
| 7 | [d07.md](d07.md) | Placebo controls | practitioners | placebo 0/200 [F], arm rules, threshold calibration, the sentinel, a "dirty" placebo mini-case |
| 8 | [d08.md](d08.md) | Red-teaming our own formula | skeptics | five attacks on the method itself, the 11-DoF registry, what patches and what cannot be patched |
| 9 | [d09.md](d09.md) | Where the method fails | everyone | three constitutive limits, the T0–T7 solver and its eight objects, the carrier map, the open-data ceiling |
| 10 | [d10.md](d10.md) | Data and licenses | practitioners | USPTO public domain, the PatentsView→ODP migration, Ngram CC BY 3.0, the forbidden-phrases list |
| 11 | [d11.md](d11.md) | FAQ (30 questions) | everyone | six blocks: essence, procedure, statistics, honesty, applicability, products |
| 12 | [d12.md](d12.md) | Glossary (90 terms, EN-primary) | everyone | seven sections, a ★-core of 12 terms, Russian equivalents inline |

Total: 12 pages + README. Every page is self-sufficient (no prior reading
required), at least 180 lines, and carries the disclaimer block, at least one
worked example, and a written "Check yourself" section.

---

## Reading routes

**"Just let me understand" (≈30 minutes):** d01 → d09 → d11 → d12 (★ terms).
Gives you the honest picture: what the method does, where it breaks, and the
answers to the questions a skeptic asks first.

**"I want to run this myself" (≈2 hours + your own case):** d01 → d02 → d05 →
d06 → d07 → d04 → d03 → d12. After d05 you are expected to open your own case —
one pair of atoms from your own field — and carry it through every page, the
same way the EN field manual carries Maya's case.

**"Skeptic / buyer" (≈40 minutes):** d01 §6 (the golden FAIL) → d08 (attacks on
our own formula) → d09 (limits) → d10 (licenses and the forbidden list) → d11
(questions 19, 29, 30). The test being run: does the method know its own holes
and say "no" to its own results.

---

## Portal conventions

1. **Tagging.** [F] — verified fact with a named source; [C] — constructed
   example or illustrative calculation; [J] — judgment/hypothesis;
   "not verified" — unconfirmed, check before use. All analysis numbers
   (0.445/0.950, 39,791, 42.8M, placebo 0/200, z = 2.615/3.0, n_min 30–50,
   1,143,135 triplets) are [F]; every teaching table (Maya-style pairs, toy
   vocabularies) is [C].
2. **Forbidden phrasings** (the method's standard: the project's legal frame §3): "guarantee",
   "the only one", "100%", "we will predict exactly", "patent search" as a
   service item. In disclaimers only the negations are allowed ("does not
   guarantee").
3. **Register.** Documentation, not marketing. No selling calls to action on
   these pages; prices are out of scope (the method's standard lives in the project's price rules).
4. **Terminology.** English-first with the Russian equivalent inline where the
   term originates in the RU corpus. The method's standard term for deficit findings is
   "segments that look unoccupied in open data" — never "deficit verdict"
   [method rule #16].
5. **Cross-links.** Relative Markdown links (d02.md etc.); every page ends
   with a navigation table and a STATUS line.
6. **Sources.** Every file ends with a "Page sources" block naming corpus
   files (the method's guide, the method's guide, manual_en, NOTES.md,
   the project's internal standard, the report disclaimer the method's standard, r3_licenses_fast, the method's standard,
   site/about.html).

---

## Consistency with the method's standard

Checked during revision (see "Quality-control passes" below):

- prices never appear in the portal (price the method's standard = the project's price rules; d10 points
  to it without duplicating it) — conflict #15 excluded by construction;
- disclaimer phrasing follows the project's legal frame §2 / report skeleton §1.5
  (one fixed block, no "guarantee" wording);
- deficit terminology follows method rule #16;
- the golden case is stated as "60 data rows (61 file lines with the header)"
  — method rule #14;
- "not verified" is preserved exactly where the corpus records it (the exact
  functional form of ν, full application texts in bulk, legacy PatentsView
  terms, commercial terms of arXiv/OpenAlex/NYPL/CAP, power tables).

---

## Quality-control passes (two passes, both done)

- **Cycle 1 — the skeptical buyer's eyes.** Every file re-read after drafting;
  weak spots strengthened: the "why should I believe a FAIL is good news"
  paragraph added to d01 §6; a USPTO claim-language worked example added to
  d02 §5; the "same μ, different worlds" contrast table added to d03 §3; a
  "who could have built this pair" naming exercise added to d04 §1; a
  realistic first-run time budget added to d05 §0; a "hash survives what?"
  boundary table added to d06 §4; a dirty-placebo mini-case tightened in
  d07 §9; an attacker-cost breakdown added to d08 §3; a "test your own
  object" mini-solver added to d09 §5; a license checklist walkthrough added
  to d10 §10; three hard questions (19, 24, 30) sharpened in d11; duplicated
  paragraphs between d01 and d03 removed.
- **Cycle 2 — the honesty editor's eyes.** grep pass for forbidden words;
  every [F]-number cross-checked against the corpus (NOTES, demo_evidence,
  r3_licenses_fast, the method's standard); verified that no page promises an outcome;
  verified "not verified" markers sit on everything unconfirmed; cross-links
  checked page-to-page; the method's standard alignment checked (terminology #16, golden case
  #14, disclaimers #7); tag drift between RU [Ф]/[С]/[Г] and EN [F]/[C]/[J]
  audited on every converted claim.

---

## What is deliberately NOT in this portal

- Prices and tiers (the method's standard = the project's price rules; commercial pages live in site/).
- Full guide chapters (the method's guide + the method's guide remain the source;
  this portal is compressed documentation, not a book clone).
- Pipeline code (the alien.py repository; the portal only gives command
  templates).

## Known limitations of the portal (stated honestly)

- Pages are documentation of a protocol whose external validation run has not
  been performed; the status "scheme with a ready protocol" is quoted, not
  upgraded.
- d05 contains script templates [C], not production code; real runs belong to
  the method's repository.
- License checks are dated 2026-12-17; source terms change (the PatentsView→
  ODP migration is a live example) — re-verify before every commercial run
  using the d10 §10 checklist.

STATUS: DONE
