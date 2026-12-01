import unittest

import numpy as np

from pagerank import CSRGraph
from pagerank.metrics import top_k_overlap
from pagerank.power import power_iteration
from pagerank.solvers import solve_gauss_seidel, solve_gmres, solve_jacobi


class SolverTests(unittest.TestCase):
    def test_sparse_solvers_match_power_iteration(self):
        graph = CSRGraph.from_edges(
            [(0, 1), (0, 2), (1, 2), (2, 0), (3, 2)], nodes=range(4)
        )
        expected = power_iteration(graph, tolerance=1e-11).vector
        for solver in (solve_jacobi, solve_gauss_seidel, solve_gmres):
            result = solver(graph, tolerance=1e-10, max_iterations=2000)
            self.assertTrue(result.converged, solver.__name__)
            np.testing.assert_allclose(result.vector, expected, atol=1e-8)

    def test_top_k_overlap(self):
        self.assertEqual(top_k_overlap([1, 3, 2], [2, 1, 3], 2), 1)


if __name__ == "__main__":
    unittest.main()
