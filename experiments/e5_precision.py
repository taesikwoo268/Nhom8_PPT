"""E5: float32 versus float64 sparse PageRank on the same graph.

Part 1 (``e5_precision.csv``): for each tolerance, both precisions run with the
*same* stopping tolerance and are compared with one float64 reference computed
at ``REFERENCE_TOLERANCE``. Each row reports iterations, the probability sum,
the L1 error against the reference and the median run time.

Part 2 (``e5_normalization.csv``): a fixed number of plain Google-matrix
products, with and without L1 renormalization after every step, to show how
the probability sum drifts in each precision.
"""

import numpy as np

from pagerank.generators import preferential_attachment
from pagerank.google import google_matvec
from pagerank.graph import CSRGraph
from pagerank.power import power_iteration

from .common import write_table
from .measure import repeat_timing, write_environment

SEED = 23
NODES = 2000
DAMPING = 0.85
TOLERANCES = (1e-4, 1e-5, 1e-6, 1e-7)
REFERENCE_TOLERANCE = 1e-12
MAX_ITERATIONS = 1000
REPEATS = 15
DRIFT_STEPS = 1000
CHECKPOINTS = (10, 50, 100, 500, 1000)
PRECISIONS = (("float32", np.float32), ("float64", np.float64))


def _convert(graph: CSRGraph, dtype) -> CSRGraph:
    """Cast the hyperlink matrix once, so timed runs do not include the cast."""
    if graph.H.dtype == np.dtype(dtype):
        return graph
    return CSRGraph(graph.nodes, graph.H.astype(dtype), graph.dangling)


def precision_rows(graph: CSRGraph, reference: np.ndarray):
    rows = []
    for tolerance in TOLERANCES:
        for label, dtype in PRECISIONS:
            prepared = _convert(graph, dtype)

            def solve():
                return power_iteration(
                    prepared,
                    damping=DAMPING,
                    tolerance=tolerance,
                    max_iterations=MAX_ITERATIONS,
                    dtype=dtype,
                )

            result = solve()
            timing = repeat_timing(solve, REPEATS)
            rows.append(
                {
                    "tolerance": tolerance,
                    "precision": label,
                    "iterations": result.iterations,
                    "converged": result.converged,
                    "final_step_l1": result.errors[-1],
                    "probability_sum": float(result.vector.sum(dtype=np.float64)),
                    "l1_error_vs_reference": float(
                        np.abs(result.vector.astype(np.float64) - reference).sum()
                    ),
                    "median_seconds": timing["median"],
                    "stdev_seconds": timing["stdev"],
                    "repeats": REPEATS,
                }
            )
    return rows


def normalization_rows(graph: CSRGraph, reference: np.ndarray):
    rows = []
    for label, dtype in PRECISIONS:
        prepared = _convert(graph, dtype)
        for normalized in (False, True):
            vector = np.full(graph.node_count, 1.0 / graph.node_count, dtype=dtype)
            for step in range(1, DRIFT_STEPS + 1):
                vector = np.asarray(google_matvec(prepared, vector, DAMPING), dtype=dtype)
                if normalized:
                    vector /= vector.sum(dtype=np.float64)
                if step in CHECKPOINTS:
                    total = float(vector.sum(dtype=np.float64))
                    rows.append(
                        {
                            "precision": label,
                            "normalized": normalized,
                            "step": step,
                            "abs_sum_minus_1": abs(total - 1.0),
                            "l1_error_vs_reference": float(
                                np.abs(vector.astype(np.float64) - reference).sum()
                            ),
                        }
                    )
    return rows


def run():
    graph = preferential_attachment(NODES, seed=SEED)
    reference = power_iteration(
        graph,
        damping=DAMPING,
        tolerance=REFERENCE_TOLERANCE,
        max_iterations=MAX_ITERATIONS,
    ).vector
    write_table("e5_precision", precision_rows(graph, reference))
    write_table("e5_normalization", normalization_rows(graph, reference))
    write_environment()
    return (
        f"E5: float32 vs float64 at equal tolerance {TOLERANCES}, "
        f"plus {DRIFT_STEPS}-step normalization drift; environment saved"
    )
