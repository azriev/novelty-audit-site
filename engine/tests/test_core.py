# -*- coding: utf-8 -*-
"""Unit-тесты статистического ядра alien_audit (порт проверки enrichment_core).

Основано на контракте enrichment_core.py форка #11 (research/alien-forks/tooling)
и фактах реестра: F-015 (ядро), F-017 (self-test 3/3 + placebo 0/200),
F-021 (golden-числа: z=2.615, EF=1.6, p≈0.011507...).

Runner (только stdlib, без pytest):
    python -m unittest discover -s tests -v      # cwd = engine/
"""
from __future__ import annotations

import math
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import alien_audit as aa  # noqa: E402


class TestHypergeom(unittest.TestCase):
    def test_sf_golden_value(self):
        """P(X>=8), X~Hypergeom(M=20,K=10,n=10) — канон-число golden-кейса."""
        p = aa.hypergeom_sf(8, 20, 10, 10)
        self.assertTrue(math.isclose(p, 0.011507068782610578, rel_tol=1e-9))

    def test_sf_edge_cases(self):
        self.assertEqual(aa.hypergeom_sf(0, 20, 10, 10), 1.0)
        self.assertEqual(aa.hypergeom_sf(8, 20, 0, 10), 1.0)
        self.assertEqual(aa.hypergeom_sf(8, 20, 10, 0), 1.0)
        # k больше максимума распределения -> 0
        self.assertEqual(aa.hypergeom_sf(11, 20, 10, 10), 0.0)

    def test_sf_matches_loggamma_fallback(self):
        """scipy-путь и log-gamma fallback совпадают в пределах 1e-12 (rel)."""
        if not aa.HAVE_SCIPY:
            self.skipTest("scipy отсутствует — fallback уже является рабочим путём")
        k, M, K, n = 8, 20, 10, 10

        def _lchoose(a, b):
            if b < 0 or b > a:
                return -math.inf
            return math.lgamma(a + 1) - math.lgamma(b + 1) - math.lgamma(a - b + 1)

        total = sum(math.exp(_lchoose(K, x) + _lchoose(M - K, n - x) - _lchoose(M, n))
                    for x in range(k, min(K, n) + 1))
        self.assertTrue(math.isclose(aa.hypergeom_sf(k, M, K, n), total,
                                     rel_tol=1e-12))

    def test_baseline_golden(self):
        mean, std, z = aa.hypergeom_baseline(8, 20, 10, 10)
        self.assertAlmostEqual(mean, 5.0, places=12)
        # var = 10*0.5*0.5*(20-10)/(20-1) = 25/19
        self.assertAlmostEqual(std, math.sqrt(25.0 / 19.0), places=12)
        self.assertAlmostEqual(z, (8 - 5) / math.sqrt(25.0 / 19.0), places=12)
        self.assertAlmostEqual(round(z, 3), 2.615, places=12)

    def test_enrichment_factor(self):
        self.assertAlmostEqual(aa.enrichment_factor(8, 10, 10, 20), 1.6, places=12)
        self.assertEqual(aa.enrichment_factor(0, 0, 10, 20), 0.0)
        self.assertEqual(aa.enrichment_factor(5, 10, 0, 20), 0.0)


class TestBH(unittest.TestCase):
    def test_all_pass_when_small(self):
        mask = aa.benjamini_hochberg([0.01, 0.04, 0.03, 0.005], q=0.05)
        self.assertEqual(list(mask), [True, True, True, True])

    def test_step_up_cutoff(self):
        mask = aa.benjamini_hochberg([0.001, 0.5], q=0.05)
        self.assertEqual(list(mask), [True, False])

    def test_empty(self):
        self.assertEqual(list(aa.benjamini_hochberg([])), [])


class TestCohortEnrichment(unittest.TestCase):
    def test_golden_cohorts(self):
        """Прямой прогон golden-входа через ядро: z=2.615, EF=1.6, BH-pass,
        cohort_pass=False (z < 3.0) — без CLI, чистое ядро."""
        items, selected, tagged, cohort_ids = aa.load_input(
            str(aa.GOLDEN_INPUT), "cohort", "selected", "tagged")
        labels = sorted(set(map(str, cohort_ids.tolist())))
        lmap = {lab: i for i, lab in enumerate(labels)}
        cids = [lmap[str(c)] for c in cohort_ids.tolist()]
        res = aa.cohort_enrichment(selected, tagged, cids)
        by = {r.cohort: r for r in res}
        for cid in (lmap["A"], lmap["B"]):
            r = by[cid]
            self.assertEqual((r.M, r.K, r.n, r.k), (20, 10, 10, 8))
            self.assertAlmostEqual(round(r.z, 3), 2.615)
            self.assertAlmostEqual(round(r.ef, 4), 1.6)
            self.assertTrue(r.bh_pass)
            self.assertFalse(r.passes)
        # контроль пустого enrichment: когорта C (n=0) не проходит
        c = by[lmap["C"]]
        self.assertEqual(c.n, 0)
        self.assertFalse(c.passes)

    def test_combine_min_cohorts(self):
        items, selected, tagged, cohort_ids = aa.load_input(
            str(aa.GOLDEN_INPUT), "cohort", "selected", "tagged")
        labels = sorted(set(map(str, cohort_ids.tolist())))
        lmap = {lab: i for i, lab in enumerate(labels)}
        cids = [lmap[str(c)] for c in cohort_ids.tolist()]
        res = aa.cohort_enrichment(selected, tagged, cids)
        combined = aa.combine_cohorts(res, min_cohorts=2)
        self.assertFalse(combined["is_hit"])
        self.assertEqual(combined["n_passing_cohorts"], 0)


class TestPlacebo(unittest.TestCase):
    def test_deterministic_same_seed(self):
        sizes = [20, 20, 20]
        tcounts = [10, 10, 1]
        a = aa.placebo_rate(sizes, tcounts, 20, n_placebo=50, seed=12345)
        b = aa.placebo_rate(sizes, tcounts, 20, n_placebo=50, seed=12345)
        self.assertEqual(a["hits"], b["hits"])
        self.assertEqual(a["rate"], b["rate"])

    def test_golden_seed_zero_hits(self):
        """Канон placebo 0/200 при seed 20260301 на размерах golden-кейса."""
        pl = aa.placebo_rate([20, 20, 20], [10, 10, 1], 20,
                             n_placebo=200, seed=20260301)
        self.assertEqual(pl["hits"], 0)
        self.assertEqual(pl["n_placebo"], 200)
        self.assertTrue(pl["passed"])


class TestCoreSelfTest(unittest.TestCase):
    def test_planted_signal_detected(self):
        """F-017: self-test ядра находит 3 засаженные когорты, placebo <= 5%."""
        out = aa.self_test(seed=20260301)
        self.assertTrue(out["self_test_passed"])
        self.assertTrue(out["signal_detected"])
        self.assertEqual(set(out["combined"]["passing_cohort_ids"]), {0, 1, 2})
        self.assertLessEqual(out["placebo"]["rate"], aa.PLACEBO_MAX_RATE)


if __name__ == "__main__":
    unittest.main()
