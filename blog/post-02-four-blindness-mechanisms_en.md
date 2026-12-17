# Four mechanisms that make "blank spots" invisible to the eye

**Series:** the novelty-audit method · Post 2 of the series "How not to deceive yourself when choosing a topic"
**Date:** 2026-12-17 · **Tag:** #useful
**Claim labeling:** [F] — confirmed by a source; [S] — estimate/judgement; [G] — hypothesis. Unverifiable is marked "not confirmed".

> **The channel's honest frame (one for all posts):** the method we write about is a measurer heuristic. It is **not validated** as a predictor: it shows where the field is crowded and where it is quiet, but it cannot tell whether a topic will "take off". We do not sell predictions and promise none in these posts.

---

## The setup: why "just search better" does not solve it

In the first post of the series we examined why "googled it — 0 results" is not evidence of a topic's emptiness. Here we go one level deeper: the point is not that people "search badly" and need an explanation of `AND`/`OR` operators and synonyms. The point is that between your eye and the field's real picture stand **four systematic mechanisms of blindness** that diligence does not remove. You can search hard, conscientiously and long — and get a picture biased in all four places at once.

Knowing these mechanisms is useful twice over. First, you will stop trusting your own eyeballed "map of the field". Second — and less obviously — you will start understanding why other people's "maps of the field" (reviews, reports, conference talks) are also biased, and in exactly which direction.

## Mechanism 1: search surfaces the over-represented

Any search system — publication, patent, web — ranks by popularity proxies: citations, links, term occurrence, freshness, graph connectivity. This is not a defect of the developers, it is the design: ranking "by truth" is impossible, so they rank by what can be counted.

The consequence is fundamental: **a search system is built to lift to the top what is already occupied by a crowd**. An occupied topic generates many texts; many texts give many term occurrences; many occurrences — high ranking on any query, even a clumsy one. An unoccupied or weakly occupied topic does not generate this cloud — and sinks, even if formally present in the index.

Hence the working formula: "I searched and found nothing" is logically equivalent to "**this is not over-represented in this particular web index**" — and nothing more. Everything else you derive from it is your interpretation, not data.

Check it on yourself [S, an exercise]: take a review you read in the last month. How many directions in it are called "under-studied"? Usually three to seven. And how many actually unoccupied cells are there in that area, counted honestly, over a dictionary of concept combinations? Hundreds to thousands [S]. The two-to-three-orders-of-magnitude gap arises because the review's author listed what they **remembered**, not what is absent. Listing what is present is easy; seeing what is absent is a separate task for which memory and search results are unsuited.

## Mechanism 2: you search with someone else's — actually, your own — dictionary

Each discipline keeps its own vocabulary — and that is not a terminological whim but a consequence of disciplines arising independently and solving different problems. The same object is called a "feature" in bioinformatics, a "descriptor" in chemistry, an "instrument" in economics. A bundle described as "recognition" in one discipline is "classification" in another, "detection" in a third, and a metaphor entirely in a fourth.

Searching with one dictionary, you get access to exactly one sector of the literature. In a neighboring sector the same bundle may be: (a) long occupied — and then your "white space" is fictitious; or (b) a genuine deficit may live there, invisible from your dictionary.

The classic public case, which we examine in full in the fourth post, is Swanson linking [F, a known episode in the history of information science]: the link "fish oil → lowers blood viscosity → helps with Raynaud's disease" existed in the literature for decades as **two non-intersecting halves** — one half published in nutrition journals, the other in vascular medicine. Nobody connected them until, in 1986, Don Swanson assembled the link from two bibliographies. To the eye this "empty" link was invisible for about thirty years — not because it "did not exist" but because its parts lived in different dictionaries, and no human read both dictionaries.

Practical conclusion: any novelty query must be repeated in at least **three dictionaries** — your native one and those of two neighboring disciplines touching your object from different sides. This does not guarantee completeness, but it breaks the cheapest self-deceptive link.

## Mechanism 3: the seams between fields are invisible from inside a field

The third mechanism is institutional. Work at the seam of two disciplines finds itself in an awkward position: reviewers from your area judge it by your area's criteria (and often reject it: "this is not our method"), your area's journals do not know which rubric to put it in, conference programs have no section for it. As a result, seam works are published less often, cited worse, and indexed "smearily" — their terms do not consolidate.

And it is precisely at the seams that under-filled cells most often live: a combination "a method from field A × a task from field B" can be meaningful, useful and at the same time undone by anyone, because there was **nobody to do it**: people from field A lack the motivation and the vocabulary of field B, and vice versa.

The consequence for your intuition: sitting inside a field, you structurally do not see its seams — not because you are a bad observer, but because the visibility of seams is undermined by the very structure of scientific communication. This means that the feeling "at the seam of X and Y everything has been done" (or "everything is free"), obtained from inside one field, carries little weight. An external measurer is needed that looks at both dictionaries simultaneously and counts frequencies, not one that listens to visibility.

## Mechanism 4: "quiet" ≠ "empty" ≠ "free"

The fourth mechanism is semantic, and it is the most insidious because it masquerades as being well-informed. When you say "the topic is empty", three fundamentally different states of the field can stand behind that word:

- **Quiet** — the topic was occupied, interest faded: the fashion wave passed, the lead group switched, papers stopped coming out. In the data this looks like a frequency peak in the past and a decline toward the present.
- **Empty** — nobody has ever tried to combine it. In the data — frequencies at the chance expectation or below across the whole history.
- **Free** — the combination was tried, a negative result was obtained, and it is known to a narrow circle of insiders but **never entered the index**: negative results are published rarely, and "we tried, it didn't work" in dissertation reports and lab journals is in principle invisible to a search engine.

Intuition glues all three states into one feeling of "open". Meanwhile **the strategies for them are opposite**:

| State | What it means | Working strategy | Main risk |
|---|---|---|---|
| Quiet | the fashion passed, a knowledge base accumulated | take the ready-made and repackage: a review, a methodological systematization, a transfer to an adjacent area | ending up in a "trend cemetery" with no living interest [S] |
| Empty | the bundle was never combined | first a meaningfulness test: is there a causal chain, why connect this at all | spending years on a meaningless combination |
| Free | a hidden negative result exists | reconnaissance is needed: conferences, informal channels, letters to authors of neighboring works | "entering a grave you don't know about": repeating someone else's failure [S] |

Without measurement, the choice among these strategies is a coin toss. With measurement — at minimum it becomes known *which* of the three states you are observing, and that already changes the plan of action. Note: even measurement does not remove the risk — negative results and insider knowledge remain outside any open indexes. We say this directly, because "a full novelty check" is a product that exists nowhere; the honest formulation is "risk reduction on open data" [S].

## How the four mechanisms work together

The worst case is when all four mechanisms act simultaneously, and that is the usual case, not the rare one. A typical scenario: a PhD student (1) searches in one index that lifts the over-represented; (2) with one dictionary, native to their department; (3) inside one field, not seeing the seams; (4) interprets any silence as "free", without distinguishing quiet/empty/hidden-occupied. The resulting "map of the field" turns out biased in all dimensions at once — and at the same time looks convincing, because each step alone seems sane ("but I did search!").

The countermeasures correspond to the mechanisms and add up to a minimal protocol:

1. **Against mechanism 1** — do not trust the results as a measure; compute the expectation (a chance baseline), not the finds.
2. **Against mechanism 2** — multi-dictionary search: at least three dictionaries of neighboring disciplines.
3. **Against mechanism 3** — a targeted look at the seams: pairs "method × task" from different areas, not only your field's "hot center".
4. **Against mechanism 4** — distinguishing the states by dated frequencies: is there a peak in the past (quiet), an even zero against the expectation (empty) — and the honest admission that "free" is not determinable from open data, only improbable.

This is already the skeleton of our method. In full — with the dictionary frozen before the data reveal, thresholds and a multiple-comparisons correction — it is described on the ["About the method"](../about_en.html) page, and the tool's open test is at ["Check us in 5 minutes"](../demo_en.html).

## How to check yourself for blindness: a mini-protocol for one evening

The four mechanisms are not a sentence but a checklist of countermeasures. Here is a minimal self-check protocol that requires none of our tools and takes one evening [S]:

1. **Dictionaries (against mechanism 2).** Write out 10 key terms of your topic. For each, find the translation into the language of two neighboring disciplines — not linguistic but terminological: what would the neighbor call the same object? You get a 10 × 3 table; its gaps are the holes of your map of the field.
2. **Carrier types (against mechanism 1).** Answer: if the topic is occupied, where exactly would the traces lie? A paper? A patent? A standard? A technical report? A dissertation? Check each carrier type separately, not only the usual database.
3. **Seams (against mechanism 3).** Compose 5 pairs "a method from a foreign area × a task from yours". For each — a quick search over both dictionaries of the pair. Mark which pairs you had never considered before — and honestly ask yourself why.
4. **Three states (against mechanism 4).** For your topic, build a rough publications-by-year curve (years × number of relevant works in any open index). A peak in the past? An even zero? Growth after a new technology appeared? Write down which state — quiet/empty — this points to, and what you will do in each case.

Important: this protocol **does not replace measurement** — it computes no chance expectation and makes no multiplicity corrections. It removes the crude biases before you spend something serious on the topic. The full measurer, its freeze and controls are described on the ["About the method"](../about_en.html) page and in the fifth post of the series; the tooling's open test — at ["Check us in 5 minutes"](../demo_en.html).

## A self-check

1. Recall a topic you yourself considered "empty". Which of the four mechanisms most likely explains its "emptiness"?
2. Name, for your area, the dictionary of a neighboring discipline in which "the same" problem is called by other words. If you cannot — that is the hole in your map of the field.
3. Your latest "fresh" idea: is it *quiet*, *empty* or *free*? By what, other than a feeling, did you distinguish that?

**Tag:** #useful

---

*Disclaimer: this material is informational and analytical; it is not scientific expertise, legal advice, or a promise of results. The heuristic method (formula v3) is not validated as a predictor; predictions are not provided and not sold. All statements are labeled [F]/[S]/[G]; examples marked [S] are training illustrations, not client data.*

*Дисклеймер: материал носит информационно-аналитический характер и не является научной экспертизой, юридической консультацией или гарантией результата. Метод-эвристика (формула v3) не валидирована как предсказатель; предсказания не оказываются и не продаются. Все утверждения маркированы [Ф]/[С]/[Г]; «не подтверждено» означает отсутствие проверки.*
