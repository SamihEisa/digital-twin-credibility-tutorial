import contextlib
import io
import json
import unittest
from math import fsum, isclose

from credibility.cloud import cloud_mass, mean_squared_error, parameters
from credibility.evidence import (
    NegativeTrustError, belief_js, combine, dempster, deng_entropy, distance,
    improved, murphy, normalize, shapley_values, singleton_mass, sufficiency,
    vector, weighted_average, xiao_style,
)
from reproduce import ROOT, generate_report, load_data, masses

DATA = load_data()
NETWORK = DATA["experiment_4"]


class Fundamentals(unittest.TestCase):
    def test_conflict_and_set_intersections(self):
        excellent, good = frozenset({"Excellent"}), frozenset({"Good"})
        self.assertAlmostEqual(distance({excellent: 1}, {excellent | good: 1}), 0.5**0.5)
        self.assertAlmostEqual(deng_entropy({excellent | good: 1}), 1.584962500721156)
        self.assertEqual(belief_js({excellent: 1}, {good: 1}), 1)
        with self.assertRaisesRegex(ValueError, "total conflict"):
            dempster({excellent: 1}, {good: 1})
        self.assertEqual(dempster({excellent: 1}, {excellent | good: 1}), ({excellent: 1}, 0))

    def test_shapley_additive_game(self):
        self.assertEqual(shapley_values({0: 0, 1: 2, 2: 3, 3: 5}, 2), (2, 3))

    def test_shapley_weighting_is_invariant_to_scale_and_order(self):
        case = DATA["experiment_2"]
        inputs, quality = masses(case["inputs"]), case["sufficiency"]
        trace = improved(inputs, quality)
        scaled = improved(inputs, [q * 2 for q in quality])
        reversed_trace = improved(inputs[::-1], quality[::-1])
        self.assertAlmostEqual(fsum(trace.shapley), trace.coalitions[7])
        for a, b, c in zip(trace.weights, scaled.weights, reversed_trace.weights[::-1]):
            self.assertAlmostEqual(a, b)
            self.assertAlmostEqual(a, c)
        self.assertAlmostEqual(fsum(trace.weights), 1)
        self.assertAlmostEqual(fsum(trace.fused.values()), 1)
        self.assertEqual(improved(inputs[:1]).fused, inputs[0])

    def test_cloud_and_observations(self):
        intervals = NETWORK["cloud_intervals"]["C12"]
        self.assertEqual(parameters(intervals)[0], (95, 10 / 2.355, 0.01))
        self.assertAlmostEqual(mean_squared_error([1, 2], [2, 4]), 2.5)
        with self.assertRaises(ValueError):
            mean_squared_error([1], [1, 2])
        self.assertEqual(cloud_mass(94, intervals, seed=3), cloud_mass(94, intervals, seed=3))
        self.assertAlmostEqual(fsum(cloud_mass(94, intervals).values()), 1)


class PaperCases(unittest.TestCase):
    def test_conflicting_sensor_baselines(self):
        case = DATA["experiment_1"]
        evidence = masses(case["inputs"])
        self.assertEqual(vector(combine(evidence)), tuple(case["published"]["Dempster"]))
        self.assertEqual(tuple(round(x, 4) for x in vector(murphy(evidence))),
                         tuple(case["published"]["Murphy"]))
        xiao_delta = abs(vector(xiao_style(evidence))[0] - case["published"]["Xiao"][0])
        self.assertLess(xiao_delta, 0.0002)
        proposed_delta = abs(vector(improved(evidence).fused)[0] - case["published"]["Proposed"][0])
        self.assertLess(proposed_delta, 0.002)

    def test_quality_shifts_leading_grade(self):
        case = DATA["experiment_2"]
        evidence = masses(case["inputs"])
        self.assertEqual(max(improved(evidence).fused, key=improved(evidence).fused.get),
                         frozenset({"Fair"}))
        weighted = vector(improved(evidence, case["sufficiency"]).fused)
        self.assertEqual(max(weighted), weighted[1])
        case = DATA["experiment_3"]
        weighted = vector(improved(masses(case["inputs"]), sufficiency(case["relative_quality"])).fused)
        self.assertEqual(max(weighted), weighted[0])

    def test_c12_published_checkpoint(self):
        inputs = masses(NETWORK["C12_experts_table_10"])
        reference = NETWORK["C12_trace"]
        trace = improved(inputs, NETWORK["C12_sufficiency"])
        for i, distances in enumerate(reference["distances"]):
            self.assertTrue(all(isclose(a, b, abs_tol=0.0001)
                                for a, b in zip(trace.distances[i], distances)))
        for a, b in zip(trace.adjusted_information, reference["adjusted_information"]):
            self.assertAlmostEqual(a, b, places=4)
        weight_product = normalize(a * b for a, b in zip(reference["trust"],
                                                        reference["adjusted_information"]))
        self.assertGreater(max(abs(a - b) for a, b in zip(weight_product, reference["weights"])), 0.08)
        replay = weighted_average(inputs, reference["weights"])
        self.assertEqual(tuple(round(x, 4) for x in vector(replay)[::-1]), tuple(reference["average"]))
        self.assertAlmostEqual(vector(combine([replay] * 5))[0], 0.6400, places=4)

    def test_network_output_and_negative_trust(self):
        evidence = masses(NETWORK["indicators_table_15"])
        quality = NETWORK["indicator_importance"]
        result = vector(improved(evidence, quality).fused)
        self.assertAlmostEqual(result[0], 0.9830, places=4)
        self.assertAlmostEqual(fsum(NETWORK["published_table_16"]["Proposed"]), 1.0314)
        with self.assertRaises(NegativeTrustError) as err:
            improved(evidence, quality, singleton=1)
        self.assertLess(err.exception.shapley[2], 0)

    def test_report_and_notebook(self):
        self.assertEqual((ROOT / "results" / "reproduction.md").read_text(encoding="utf-8"),
                         generate_report())
        notebook = json.loads((ROOT / "tutorial.ipynb").read_text(encoding="utf-8"))
        namespace = {"__name__": "__main__"}
        for cell in notebook["cells"]:
            if cell["cell_type"] == "code":
                with self.subTest(cell=cell["id"]), contextlib.redirect_stdout(io.StringIO()):
                    exec(compile("".join(cell["source"]), cell["id"], "exec"), namespace)


if __name__ == "__main__":
    unittest.main()
