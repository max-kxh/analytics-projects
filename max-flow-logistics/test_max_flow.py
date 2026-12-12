import unittest

from max_flow import distribution_edges, max_flow


class FlowTests(unittest.TestCase):
    def test_scenarios_match_min_cut(self):
        for limit, expected in [(5, 12), (8, 14)]:
            edges = distribution_edges(limit)
            value, reached, _ = max_flow(edges, "Source", "Sink")
            self.assertEqual(value, expected)
            self.assertEqual(sum(c for u, v, c in edges if u in reached and v not in reached), value)

    def test_residual_reverse_arc(self):
        edges = [("s", "a", 1), ("s", "b", 1), ("a", "x", 1),
                 ("a", "y", 1), ("b", "x", 1), ("x", "t", 1), ("y", "t", 1)]
        value, _, steps = max_flow(edges, "s", "t")
        self.assertEqual(value, 2)
        self.assertEqual(steps[1][0], ["s", "b", "x", "a", "y", "t"])

    def test_parallel_arcs_and_disconnected_sink(self):
        self.assertEqual(max_flow([("s", "t", 1), ("s", "t", 3)], "s", "t")[0], 4)
        self.assertEqual(max_flow([("s", "a", 2)], "s", "t")[0], 0)
