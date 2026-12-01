import time

from pagerank.generators import bow_tie_graph, preferential_attachment
from pagerank.solvers import solve_gauss_seidel, solve_gmres, solve_jacobi

from .common import write_table


def run():
    rows = []
    for name, graph in (
        ("PA-2000", preferential_attachment(2000, seed=19)),
        ("Bow-tie-800", bow_tie_graph(4, 200)),
    ):
        for solver in (solve_jacobi, solve_gauss_seidel, solve_gmres):
            start = time.perf_counter()
            result = solver(graph, damping=0.85, tolerance=1e-9, max_iterations=1000)
            rows.append(
                {
                    "graph": name,
                    "solver": solver.__name__,
                    "iterations": result.iterations,
                    "converged": result.converged,
                    "final_residual_l1": result.residuals[-1],
                    "seconds": time.perf_counter() - start,
                }
            )
    write_table("e4_solvers", rows)
    return f"E4: compared Jacobi, Gauss-Seidel, and GMRES on {len(rows) // 3} graphs"
