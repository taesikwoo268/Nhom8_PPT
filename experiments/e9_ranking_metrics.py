from pagerank.generators import preferential_attachment
from pagerank.metrics import (
    kendall_correlation,
    l1_distance,
    spearman_correlation,
    top_k_overlap,
)
from pagerank.power import power_iteration

from .common import write_table


def run():
    graph = preferential_attachment(2000, seed=31)
    reference = power_iteration(graph, damping=0.85, tolerance=1e-10).vector
    rows = []
    for damping in (0.5, 0.7, 0.85, 0.95):
        result = power_iteration(graph, damping=damping, tolerance=1e-10)
        rows.append(
            {
                "damping": damping,
                "spearman_vs_0_85": spearman_correlation(reference, result.vector),
                "kendall_vs_0_85": kendall_correlation(reference, result.vector),
                "top_10_overlap": top_k_overlap(reference, result.vector, 10),
                "l1_distance_vs_0_85": l1_distance(reference, result.vector),
            }
        )
    write_table("e9_ranking_metrics", rows)
    return "E9: compared ranking stability against d=0.85"
