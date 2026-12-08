import statistics
import time

from pagerank import CSRGraph
from pagerank.generators import (
    bow_tie_graph,
    preferential_attachment,
    six_node_edge_cases,
)
from pagerank.metrics import l1_distance
from pagerank.power import power_iteration
from pagerank.solvers import solve_gauss_seidel, solve_gmres, solve_jacobi

from .common import write_table


def _benchmark_call(fn, repeats: int = 5, warmup: int = 1):
    """Run warmup + repeated calls and return (result, median_s, mean_s, std_s)."""
    result = None
    for _ in range(warmup):
        result = fn()
    timings = []
    for _ in range(repeats):
        start = time.perf_counter()
        result = fn()
        timings.append(time.perf_counter() - start)
    median_s = float(statistics.median(timings))
    mean_s = float(statistics.mean(timings))
    std_s = float(statistics.stdev(timings)) if len(timings) > 1 else 0.0
    return result, median_s, mean_s, std_s


def _pa_with_dangling(node_count: int = 2000, step: int = 10, seed: int = 19) -> CSRGraph:
    base = preferential_attachment(node_count, seed=seed)
    target_indices, source_indices = base.H.nonzero()
    edges = [
        (base.nodes[source], base.nodes[target])
        for target, source in zip(target_indices, source_indices)
        if source % step != 0
    ]
    return CSRGraph.from_edges(edges, nodes=base.nodes)


def run():
    rows = []
    graphs = (
        ("PA-2000", preferential_attachment(2000, seed=19)),
        ("Bow-tie-800", bow_tie_graph(4, 200)),
        ("PA-2000-dangling", _pa_with_dangling(2000, step=10, seed=19)),
        ("Six-node-dangling", six_node_edge_cases()),
    )
    for name, graph in graphs:
        reference = power_iteration(
            graph, damping=0.85, tolerance=1e-12, max_iterations=2000
        ).vector
        for solver in (solve_jacobi, solve_gauss_seidel, solve_gmres):
            result, median_s, mean_s, std_s = _benchmark_call(
                lambda s=solver, g=graph: s(
                    g, damping=0.85, tolerance=1e-9, max_iterations=1000
                ),
                repeats=5,
                warmup=1,
            )
            rows.append(
                {
                    "graph": name,
                    "nodes": graph.node_count,
                    "dangling_nodes": int(graph.dangling.sum()),
                    "solver": solver.__name__,
                    "iterations": result.iterations,
                    "converged": result.converged,
                    "final_residual_l1": result.residuals[-1],
                    "l1_diff_vs_power": l1_distance(result.vector, reference),
                    "median_seconds": median_s,
                    "mean_seconds": mean_s,
                    "std_seconds": std_s,
                }
            )
    write_table("e4_solvers", rows)
    return (
        f"E4: compared Jacobi, Gauss-Seidel, and GMRES on {len(graphs)} graphs "
        "(including dangling-node cases, 5 repeats)"
    )
