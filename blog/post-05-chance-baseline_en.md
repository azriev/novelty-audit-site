# The chance baseline in two minutes: why without it any "novelty check" is self-suggestion

**Series:** the novelty-audit method · Post 5 of the series "How not to deceive yourself when choosing a topic"
**Date:** 2026-12-17 · **Tag:** #useful
**Claim labeling:** [F] — confirmed by a source; [S] — estimate/judgement; [G] — hypothesis. Unverifiable is marked "not confirmed".

> **The channel's honest frame (one for all posts):** the method we write about is a measurer heuristic. It is **not validated** as a predictor: it shows where the field is crowded and where it is quiet, but it cannot tell whether a topic will "take off". We do not sell predictions and promise none in these posts.

---

## The scene: "I found a pair nobody ever combined"

A researcher shuffles concept combinations in their area and finds a link that occurs nowhere: "googled it — zero results". In the previous posts of the series we examined why the search results are not a measurement (post 1) and why intuition is blind through four mechanisms at once (post 2). Here we get to the core of the method: **which comparison turns "it seems empty to me" into a measurement**. The answer is the chance baseline. The post is written so that you can explain the method's essence to a colleague in two minutes — and in the same evening check your "empty" pair at least roughly.

## What the chance baseline is

A working definition, without mathematics:

> **The chance baseline** — the computed expectation: how many times a pair (or bundle) of concepts would co-occur in the stream of publications **by chance**, if the concepts combined without preferences, at their own same frequencies and at the same frozen date.

Let's take the definition apart, because the whole essence is in its pieces.

"**At their own same frequencies**" — the expectation is computed not "in a vacuum" but accounting for the fact that some concepts are popular and others rare. The link "neural networks × health" should co-occur often simply because both components are frequent; its high occurrence is neither an achievement nor novelty. A link of two rare concepts should be rare — its zero may be the norm, not a find.

"**By chance, without preferences**" — we build the null hypothesis: imagine a world in which authors choose concepts for a paper as if from an urn, without substantive preferences. How many times would the pair X–Y end up in one text in such a world? That is chance.

"**At the same frozen date**" — the expectation is computed on the frozen dictionary and the fixed point t₀, not on a "current" one fitted to the result. Why this is critical — see below on Goodhart.

Now arithmetic on the fingers [S, an illustrative calculation]. Suppose the dictionary has 1000 concepts, a document carries on average 20 concepts, the stream is 10,000 documents. The probability that a specific pair (A, B) accidentally lands together in one document is roughly (20/1000) × (20/1000) = 0.0004. Over a stream of 10,000 documents that is ~4 documents. Now we compare:

- the pair co-occurred **40 times** — that is ~10× against chance: it is **over-represented**, it is actively being "chewed";
- the pair co-occurred **4 times** — exactly chance: nothing special, as expected;
- the pair co-occurred **0 times** — and here is the brake: with an expectation of 4, a zero happens by chance too. The probability of zero at an expectation of 4 is approximately e⁻⁴ ≈ 1.8% [S, a Poisson approximation]. That is, roughly one in fifty such pairs would show "zero" with no mystery at all.

The key shift of thinking: the chance baseline turns the question "are there works on topic X?" (which a search engine always answers crookedly) into the question "**what is the observed frequency of X against the expected frequency of X?**" — a question that has a number.

## Three traps the baseline closes

**Trap 1: rarity ≠ emptiness.** In a dictionary of 1000 concepts there are ~500,000 pairs [S]. Some pair must be the rarest — purely combinatorially, with no meaning at all. If you choose a pair "because it is rare", you are most likely choosing the tail of a random distribution. The baseline distinguishes: "rare — but within chance" and "rare — and statistically against the expectation".

**Trap 2: multiple comparisons.** Suppose you shuffled all 500,000 pairs and found a pair with z = 2.6. Sounds impressive? At a threshold of ~2σ, about 2.5% of the tested pairs will show that level **purely by chance** [S, a computation by the normal approximation] — that is ~12,500 false "finds" per half a million checks. That is why an honest protocol keeps: (a) strict thresholds (our defaults are z ≥ 2.5 / 3.0 [F, the defaults of the analysis arXiv:2603.01092]); (b) a multiplicity correction — BH-FDR or an equivalent [F]. Without the correction your "deficit" is a deterministic artifact of the search volume, not a discovery. One pair is never a result; only a search with a correction gives a result.

**Trap 3: Goodhart self-selection.** You came to the pair **because you like it** (beautiful, close to your expertise, "easy to believe in"), and then measured — and the measurement confirmed it. Confirmed what? Your choice. As long as the measurement follows the choice, you are part of the measuring instrument, and the procedure is circular. There is only one break of the circle — **the order**: first freeze the dictionary, the date t₀, the thresholds and the result-reading rule in writing; then open the data. The analysis from which the method grew fixes this as condition K3 — "all falsifiability rests on K3" [F, the analysis's conclusion]. Without the freeze the other steps are theater.

Let's add up the three traps: without the baseline your procedure looks like this — shuffle many pairs (trap 2), pick the rarest (trap 1), pick the one you like (trap 3), declare a "blank spot". Each step adds bias in the same direction — toward confidence in a find. The final "emptiness" is always found, even if there is nothing in the data. This is not hyperbole: in the method's analysis they separately ran a **placebo arm** — a control run on an a priori meaningless (shuffled) dictionary — and recorded how many "finds" pure noise gives. With a correctly tuned threshold the noise should give no finds at all; in our tooling 0 false hits out of 200 placebo runs are recorded [F, self-test; see for yourself — "Check us in 5 minutes"](../demo_en.html). Without a control arm you have no way to distinguish a find from self-suggestion.

## Two procedures side by side

Compare on the same start — "I want to find a free topic" [S, a didactic contrast]:

| Step | Without a baseline | With a baseline |
|---|---|---|
| Start | "Came up with a link X+Y — sounds fresh" | The niche's dictionary (200–500 atoms), t₀, thresholds, a reading rule — in writing, with a hash |
| Searching for emptiness | "Googled it — 0 results" | Shuffling pairs against the chance expectation, thresholds, BH-FDR |
| Control | "Well, obviously nobody needed it" | A placebo arm: how many "finds" pure noise gives |
| Conclusion | "A blank spot! I'm starting" | "A deficit with z=N, FDR<0.05; meaningfulness checked expert-wise; status — a measurement, not a prediction" |
| Risk | The topic is occupied/meaningless — you learn in 2 years | The risk remains, but is localized and paid for in hours, not years |

Both procedures end with a topic. The difference is whose confidence stands behind the choice: your feeling or a number against the expectation, fixed before the data reveal.

## The minimum of honesty: a checklist before any measurement

Six points without which a measurement has no right to call itself a measurement [F, the protocol from the analysis; our wording]:

1. **Freeze before the reveal.** The dictionary, t₀, thresholds, the reading rule — fixed (date + hash) before you looked at the frequencies.
2. **Chance at the same t₀.** The expectation is computed on the frozen dictionary, not on a dictionary fitted to the result.
3. **A multiplicity correction.** BH-FDR or an equivalent; bare z without a correction is not interpreted.
4. **A placebo arm.** A control run on a shuffled dictionary: how many "finds" the noise gives.
5. **Two-sided interpretation.** Over-representation ≠ "good" (it is simply being chewed), deficit ≠ "an opportunity" (the cell may be empty because there is nothing to do there) — two different diagnoses with different risks.
6. **The honest status of the conclusion.** Any result is marked: "a measurement against chance; the method is not validated as a predictor". No "the method said the topic will take off" — the method cannot do that.

Point 6 is not over-caution but a condition of the method's existence: the analysis deliberately refused to sell predictions before external validation [F, the analysis's position]. What can be sold here is discipline, not an oracle — and we do that literally: the [price list](../pricing_en.html) contains not a single line saying "prediction", and all prices are marked [G] as hypotheses.

## How to explain the method in two minutes

A working formulation for a colleague or a client:

> "We have a dictionary of the area's concepts and a dated stream of publications. We fix the dictionary and the date, count for each pair of concepts how many times it occurred **after** the date, and compare it with how many times it would have co-occurred by chance at the same concept frequencies. Pairs that co-occur much more often than chance are over-represented: they are being 'chewed'. Pairs that co-occur much less often than chance are candidates for under-filled topics. Then — a meaningfulness filter and control runs. The method does not predict success — it shows where it is crowded and where it is quiet."

Even in a shortened telling, three things cannot be dropped from this formulation: "**at the same frequencies**" (otherwise it is not chance), "**after the date**" (otherwise it is not a freeze but trend-hunting) and "**does not predict**" (otherwise you are selling an oracle that does not exist).

## How it looks in our report (so it is not abstract)

The five checklist points above are not a declaration but the actual structure of the deliverable. In a direction audit you receive:

- **a freeze line**: the date t₀, the list of the dictionary's atoms, the SHA-256 hash of the dictionary — before any frequencies;
- **a table of pairs** with observed and expected frequency and a z-score, with the threshold and the BH-FDR correction applied to the search stated;
- **the placebo-arm result** on your type of data (how many "finds" a shuffled dictionary gives);
- **a two-sided diagnosis**: which stretches are over-represented ("chewed"), which are candidate deficits, marked "artifact/not an artifact" by the controls;
- **the labeling of every statement**: [F] — visible in the corpus and checkable; [S] — our estimate; [G] — hypothesis; the measurer's status — "not validated as a predictor" — is written in the report explicitly, not in small print.

If in someone else's "novelty report" you see neither an expectation, nor thresholds, nor a multiplicity correction, nor a placebo — you are reading not a measurement but its imitation. This is a distinguishing criterion you can apply to any seller of analytics, including us: our full set of checkable artifacts is open at ["Check us in 5 minutes"](../demo_en.html) — including the frozen golden case where the tool's honest answer is FAIL.

## A frequent question: "can we do it without all this statistics, just quickly?"

We can — but then name the result honestly. A quick scan without a freeze, a chance expectation and corrections is a **filter against crude self-deceptions**, not a measurement: it catches "searched with one word", "didn't look at neighboring dictionaries", "didn't look at patents", but it will not distinguish rarity from deficit. We make such formats too (a preliminary scan on the [price list](../pricing_en.html)), but we write directly in the report: the status — a preliminary scan, not a measurement against chance. The problem is not that quick formats are bad, but that neither you nor we should call them what they are not.

## The honest limits

- All numbers in the examples are illustrative [S]; on real data both the parameters and the distributions are different.
- The chance baseline is a model, not truth: real authors combine concepts not at random, and part of the "deficit" is explained by the structure of the disciplines, not by emptiness.
- The frozen baseline in our audit is a snapshot estimate at the audit date: a reference point for future comparison, not a promise.
- The first full run (Google Books Ngram, per pre-registration) was performed — an honest FAIL; the external validation of formula v3 (a USPTO pilot and further) — the subject of future work; "not confirmed". Until it exists — we do not sell predictions.

If after this post you want to check how all of the above looks in hardware — start with ["Check us in 5 minutes"](../demo_en.html): there is a frozen case, SHA-256 hashes and step-by-step instructions, including the expected (honest) FAIL. The systematic description of the method — on the ["About the method"](../about_en.html) page; the posts of the series: [1](post-01-google-0-results_en.md), [2](post-02-four-blindness-mechanisms_en.md), [3](post-03-quiet-empty-free_en.md), [4](post-04-swanson-case_en.md).

**Tag:** #useful

---

*Disclaimer: this material is informational and analytical; it is not scientific expertise, legal advice, or a promise of results. The heuristic method (formula v3) is not validated as a predictor; predictions are not provided and not sold. All statements are labeled [F]/[S]/[G]; computations marked [S] are illustrative.*

*Дисклеймер: материал носит информационно-аналитический характер и не является научной экспертизой, юридической консультацией или гарантией результата. Метод-эвристика (формула v3) не валидирована как предсказатель; предсказания не оказываются и не продаются. Все утверждения маркированы [Ф]/[С]/[Г]; «не подтверждено» означает отсутствие проверки.*
