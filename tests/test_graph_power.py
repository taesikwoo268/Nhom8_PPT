import tempfile
import unittest
from pathlib import Path

import numpy as np

from pagerank import CSRGraph, load_edge_list, power_iteration
from pagerank.google import google_matvec
from pagerank.theory_checks import eigen_reference


class GraphAndPowerTests(unittest.TestCase):
    def test_csv_graph_builds_column_normalized_csr(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "edges.csv"
            path.write_text("source,target\nA,B\nB,C\n", encoding="utf-8")
            graph = load_edge_list(path)

        self.assertEqual(graph.nodes, ("A", "B", "C"))
        np.testing.assert_array_equal(graph.dangling, [False, False, True])
        np.testing.assert_allclose(graph.H.sum(axis=0), [[1.0, 1.0, 0.0]])

    def test_power_iteration_converges_and_agrees_with_eigen_reference(self):
        graph = CSRGraph.from_edges(
            [(0, 1), (0, 2), (1, 2), (1, 5), (2, 0), (2, 3), (3, 4), (4, 3)],
            nodes=range(6),
        )
        result = power_iteration(graph, tolerance=1e-12, max_iterations=1000)
        _, reference = eigen_reference(graph)

        self.assertTrue(result.converged)
        self.assertAlmostEqual(result.vector.sum(), 1.0)
        self.assertLess(np.linalg.norm(result.vector - reference, ord=1), 1e-10)

    def test_dangling_mass_is_redistributed(self):
        graph = CSRGraph.from_edges([(0, 1)], nodes=[0, 1])
        result = power_iteration(graph)

        self.assertTrue(result.converged)
        self.assertAlmostEqual(result.vector.sum(), 1.0)
        self.assertGreater(result.vector[1], result.vector[0])

    def test_google_matvec_preserves_mass(self):
        graph = CSRGraph.from_edges([(0, 1)], nodes=[0, 1, 2])
        vector = np.array([0.2, 0.3, 0.5])

        self.assertAlmostEqual(google_matvec(graph, vector).sum(), 1.0)


if __name__ == "__main__":
    unittest.main()
