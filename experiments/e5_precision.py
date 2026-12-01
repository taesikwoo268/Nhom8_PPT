import numpy as np

from pagerank.generators import preferential_attachment
from pagerank.power import power_iteration

from .common import write_table


def run():
    graph = preferential_attachment(2000, seed=23)
    double_result = power_iteration(graph, tolerance=1e-12, dtype=np.float64)
    single_result = power_iteration(graph, tolerance=1e-7, dtype=np.float32)
    rows = []
    for label, result in (("float32 vector", single_result), ("float64", double_result)):
        rows.append(
            {
                "precision": label,
                "iterations": result.iterations,
                "converged": result.converged,
                "probability_sum": float(result.vector.sum(dtype=np.float64)),
                "l1_difference_from_float64": float(
                    np.abs(result.vector.astype(np.float64) - double_result.vector).sum()
                ),
            }
        )
    write_table("e5_precision", rows)
    return "E5: compared float32 and float64 sparse PageRank arithmetic"
