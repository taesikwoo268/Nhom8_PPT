import numpy as np

from pagerank.generators import six_node_edge_cases
from pagerank.power import power_iteration
from pagerank.theory_checks import eigen_reference, residual_l1

from .common import write_table


def run():
    graph = six_node_edge_cases()
    result = power_iteration(graph, tolerance=1e-12, max_iterations=2000)
    eigenvalues, reference = eigen_reference(graph)
    residual = residual_l1(graph, result.vector)
    rows = [
        {
            "node": node,
            "power_iteration": result.scores[node],
            "eigen_reference": float(reference[index]),
            "absolute_error": abs(result.vector[index] - reference[index]),
            "power_residual_l1": residual,
        }
        for index, node in enumerate(graph.nodes)
    ]
    write_table("e1_reference", rows)
    dominant = eigenvalues[int(np.argmin(np.abs(eigenvalues - 1.0)))]
    return (
        f"E1: converged={result.converged}, iterations={result.iterations}, "
        f"L1 error={abs(result.vector-reference).sum():.3e}, "
        f"residual={residual:.3e}, lambda1={dominant.real:.12f}"
    )
