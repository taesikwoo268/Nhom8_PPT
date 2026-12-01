from pagerank.generators import six_node_edge_cases
from pagerank.power import power_iteration
from pagerank.theory_checks import eigen_reference

from .common import write_table


def run():
    graph = six_node_edge_cases()
    result = power_iteration(graph, tolerance=1e-12, max_iterations=2000)
    _, reference = eigen_reference(graph)
    rows = [
        {
            "node": node,
            "power_iteration": result.scores[node],
            "eigen_reference": float(reference[index]),
            "absolute_error": abs(result.vector[index] - reference[index]),
        }
        for index, node in enumerate(graph.nodes)
    ]
    write_table("e1_reference", rows)
    return f"E1: converged={result.converged}, iterations={result.iterations}, L1 error={abs(result.vector-reference).sum():.3e}"
