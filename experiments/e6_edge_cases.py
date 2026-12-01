import numpy as np

from pagerank.generators import six_node_edge_cases
from pagerank.google import google_matvec
from pagerank.power import power_iteration

from .common import write_table


def run():
    graph = six_node_edge_cases()
    google_result = power_iteration(
        graph, damping=0.85, tolerance=1e-10, max_iterations=2000
    )
    vector = np.full(graph.node_count, 1.0 / graph.node_count)
    previous = vector.copy()
    raw_steps = []
    for step in range(1, 21):
        vector = graph.H @ vector + vector[graph.dangling].sum() / graph.node_count
        raw_steps.append(
            {
                "iteration": step,
                "damping": 1.0,
                "l1_step": float(np.abs(vector - previous).sum()),
                "mass": float(vector.sum()),
            }
        )
        previous = vector.copy()
    write_table("e6_d1_periodicity", raw_steps)
    return (
        f"E6: d=0.85 converged={google_result.converged} "
        f"after {google_result.iterations} iterations; "
        "d=1 trace saved to show the periodic trap"
    )
