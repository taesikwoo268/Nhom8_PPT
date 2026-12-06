import numpy as np

from pagerank.generators import preferential_attachment
from pagerank.power import power_iteration
from pagerank.theory_checks import posterior_error_bound, spectral_bound

from .common import save_line_plot, write_table


def run():
    graph = preferential_attachment(2000, seed=7)
    rows, curves = [], []
    initializations = {
        "uniform": np.full(graph.node_count, 1.0 / graph.node_count),
        "one_hot_0": np.eye(1, graph.node_count, 0).ravel(),
    }
    for damping in (0.5, 0.7, 0.85, 0.95):
        for initialization, initial in initializations.items():
            result = power_iteration(
                graph, damping=damping, tolerance=1e-8, initial=initial
            )
            final_step = result.errors[-1]
            rows.append(
                {
                    "damping": damping,
                    "initialization": initialization,
                    "iterations": result.iterations,
                    "converged": result.converged,
                    "final_l1_step": final_step,
                    "posterior_error_bound": posterior_error_bound(damping, final_step),
                    "a_priori_bound": spectral_bound(damping, result.iterations),
                }
            )
            curves.append((f"d={damping}, {initialization}", result.errors))
    write_table("e2_convergence", rows)
    FIGURES_DIR = save_line_plot(
        "e2_convergence",
        range(1, max(len(values) for _, values in curves) + 1),
        [(label, values) for label, values in curves],
        "Iteration",
        "L1 step error",
    )
    return f"E2: compared {len(rows)} damping factors; plot={FIGURES_DIR.name}"
