# "Googled it — 0 results" ≠ the topic is free

**Series:** the novelty-audit method · Post 1 of the series "How not to deceive yourself when choosing a topic"
**Date:** 2026-12-17 · **Tag:** #useful
**Claim labeling:** [F] — confirmed by a source; [S] — estimate/judgement; [G] — hypothesis. Unverifiable is marked "not confirmed".

> **The channel's honest frame (one for all posts):** the method we write about is a measurer heuristic. It is **not validated** as a predictor: it shows where the field is crowded and where it is quiet, but it cannot tell whether a topic will "take off". We do not sell predictions and promise none in these posts. If you are looking for a discovery machine — you are in the wrong place.

---

## A scene everyone recognizes

A third-year PhD student chooses a topic. They do what nobody taught them to do differently: open Google Scholar, type in a bundle of terms — "neural networks + cereal crops", say — and look at the results. The results are meager. A couple of irrelevant links, one dissertation from a decade ago, that's it. They close the tab and write in their notebook: **"the topic is free"**.

Two years later, on this "empty" direction, they will have published a paper that a reviewer rejects with the wording "insufficient novelty, similar approaches are known". Or, conversely, two years later it turns out that a group from Korea has defended three dissertations on exactly this bundle — only all their works used the word "wheat" instead of "cereal crops", and the task itself was called "precision agriculture" — and none of these terms were in the original query.

This scene repeats thousands of times a year, in all countries and languages. And almost always it is explained by bad luck or "poor searching". But it is not about luck. The point is that from search results one **in principle cannot** obtain an answer to the question "is the topic free?" Below — why. This is not a nitpick or a quibble about wording: on this misconception people lose years of work.

## What "0 results" actually means

Let's take the mechanics apart. When you type a query into a search engine for scientific publications, the following happens: the system looks through **its index** — not "science in general" but a concrete, limited, lagging corpus of documents — and ranks what it finds by its own relevance logic. Every step of this procedure has a distortion, and all the distortions act in the same direction.

**First: the index is not science.** No search engine indexes "everything". There are articles missing from the database; there are journals that are not indexed; there are preprints posted last week that have not yet entered the update; there are dissertations lying in university repositories your engine does not cover; there are technical reports, patent applications, conference proceedings, book chapters — each carrier type lives in its own index with its own rules. "0 results" means "0 results in this particular index as of this date". That is a statement about the index, not about the field.

**Second: ranking is biased toward the occupied.** Search engines rank by popularity, connectivity, citability, SEO. A topic that dozens of groups "chew on" generates more texts, more links, more synonymous formulations — it surfaces on any query, even a clumsy one. A topic pursued by two people in two countries does not generate such a cloud — and it is easy to miss even when it is formally in the index. Consequence: the results systematically **overstate the occupancy of the visible** and systematically **hide the unoccupied**. If you draw a conclusion about emptiness from the results, you are relying on a tool biased exactly in the direction that deceives you [S].

**Third: your query is one dictionary.** The second post of the series covers this in detail; here we state: a search engine finds a work only if its authors formulated it in words that coincide with yours. Disciplines call the same things by different words; the seams between fields have no established vocabulary at all. Your "0 results" may mean that the authors of potential "competitors" wrote in another language, in other terms, in other types of publications.

**Fourth: the date.** Indexes lag. Works accepted for publication this month, preprints sent out for review, applications filed at a patent office but not yet published — none of this is in the results, although by the time you defend, it will all have been "done long ago".

In sum: "0 results" is a statement that **in one specific index, on a specific date, under one specific query formulation, nothing ranked highly enough**. From this set of conditions the statement "the topic is free" does not follow even remotely.

## "0" has no scale: zero relative to what?

But suppose you did everything right: the query in three vocabularies, in two languages, across four indexes, with a date correction. The results are still empty. Can you now say "the topic is free"?

No. And this is the most important point of the post.

Any statement "rare", "frequent", "empty", "overcrowded" is a statement **relative to an expectation**. Say you found one article for your bundle of terms. Is that many or few? Without an answer to the question "how many articles on such a bundle should exist if the terms combined at random" — the statement has no content. One article with an expectation of two hundred is an abandoned wasteland. One article with an expectation of zero point two is pure chance, noise, of which there should be a little. One article with an expectation of two thousand is a strange anomaly demanding explanation.

The numbers here are illustrative [S], but the principle itself is exact: **"0 results" has no scale until you have a computed expectation**. In any sufficiently large vocabulary of concepts there are pairs that never co-occur — simply because there are millions of pairs and the occurrence rate is unevenly distributed. Some pair must be the rarest. Your "zero" may be exactly such an accidentally-rarest pair — carrying no meaning other than that you found the tail of a distribution.

We examine the computation of this expectation — the chance baseline — in detail in the fifth post of the series and on the ["About the method"](../about_en.html) page. Here it is enough to fix the shift: the honest question is not "are there works on topic X?", but "**what is the observed frequency of X against the expected frequency of X?**" The search engine always answers the first question crookedly. The second question has a number.

## Intuition misses in both directions

A frequent objection: "but I can feel the topic is fresh, I follow the field". Unfortunately, intuition misses in both directions here, which makes it especially insidious.

In one direction: **the occupied seems empty**. A boring, unfashionable, "uninteresting" topic — for example, slow methodical routine work on standardizing measurements in a narrow class of materials — seems free because nobody makes noise about it. And it may have been occupied for decades by metrological groups.

In the other: **the empty seems occupied**. A fashionable topic seems "all done already" — while entire unoccupied stretches remain at its seams, which simply have not occurred to anyone, because everyone is looking at the same hot center you are.

An illustration from our analysis practice [S, a training example]: the bundle "LLM + cooking" looks "empty" at first glance ("surely nobody has done that"), but a check against a dictionary of dated fixations — recipe collections, food-industry technology patents — shows that "generative model + recipe" combinations start being fixed densely after 2023. The cell is not empty — it is **freshly occupied**, and you are late. The reverse example: some dull-looking combinations of patent-classification classes with terms from distant disciplines do show deficit in our measurement [S] — but even that is not yet a reason to run: a deficit must first be checked for randomness, then for meaningfulness. That is what the third and fifth posts are about.

## What to do instead of "googled it"

We do not ask you to take our word for it — on the contrary, we offer a self-check tool. Before any measurement, run your "empty" topic through three questions [F, a test from our methodology]:

1. **"What did I search for and in which words?"** If the query formulation is one, you searched with one dictionary. Write out three synonymous vocabularies from neighboring disciplines and repeat the search in each. Very often "0 results" falls apart already at this step.
2. **"What should exist if the topic were occupied?"** This is a question about the form of fixation. If a topic is occupied, its traces may look not like an arXiv paper but like a patent, a firm's technical report, a monograph chapter, a standard, a dissertation in a closed repository. If you searched only one carrier type — you searched in the wrong place.
3. **"What will I feel if it turns out the topic is occupied?"** If the answer is "nothing, I'll take another" — you are ready for an honest check. If "a pity, I've been nurturing it so long" — you are not seeking truth, you are seeking confirmation, and every next step will bend the result toward the desire. This is not a reproach, it is physiology; but that is exactly why the check must be external and frozen in advance — see the freeze section on the ["About the method"](../about_en.html) page.

These three questions are a filter against the crudest self-deceptions. They **do not replace measurement**: after them a procedure with a computed expectation, thresholds and a multiple-comparisons correction is needed. But they are free, and they cut off 90% of false "blank spots" before any statistics [S, our estimate].

## Honestly: what this post does not claim

- We do not claim that search engines are "bad". They do their job perfectly — ranking the over-represented. The problem is that this job is passed off as another one: checking a field's emptiness.
- We do not claim that empty results are useless. They are a weak, biased signal, one of many. Looking is not bad; drawing a conclusion from it is.
- We do not promise that our method "will find you a golden topic". The method measures the occupancy of stretches of a field against a random expectation and honestly labels what is known and what is hypothesis. A deficit topic's ability to "take off" is a separate question the method does not answer (the heuristic is not validated as a predictor; we do not sell predictions).

If you want to see how we treat our own tool — the ["Check us in 5 minutes"](../demo_en.html) page has an open test: a frozen reference case, hashes, step-by-step instructions. Spoiler: the reference verdict there is FAIL — our measurer refuses to confirm a weak signal, and we are prouder of that than of any "successful" pictures.

Formats of working with us are on the [price list](../pricing_en.html); all prices there are marked [G] — they are hypotheses until market validation, and we write that honestly.

**Tag:** #useful

---

*Disclaimer: this material is informational and analytical; it is not scientific expertise, legal advice, or a promise of results. The heuristic method (formula v3) is not validated as a predictor; predictions are not provided and not sold. All statements are labeled [F]/[S]/[G]; "not confirmed" means the absence of a check.*

*Дисклеймер: материал носит информационно-аналитический характер и не является научной экспертизой, юридической консультацией или гарантией результата. Метод-эвристика (формула v3) не валидирована как предсказатель; предсказания не оказываются и не продаются. Все утверждения маркированы [Ф]/[С]/[Г]; «не подтверждено» означает отсутствие проверки.*
