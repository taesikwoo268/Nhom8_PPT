import numpy as np

from pagerank.generators import preferential_attachment
from pagerank.power import power_iteration

from .common import save_line_plot, write_table


def run():
    graph = preferential_attachment(2000, seed=7)
    rows, curves = [], []
    for damping in (0.5, 0.7, 0.85, 0.95):
        result = power_iteration(graph, damping=damping, tolerance=1e-8)
        rows.append(
            {
                "damping": damping,
                "iterations": result.iterations,
                "converged": result.converged,
                "final_l1_step": result.errors[-1],
            }
        )
        curves.append((f"d={damping}", result.errors))
    write_table("e2_convergence", rows)
    FIGURES_DIR = save_line_plot(
        "e2_convergence",
        range(1, max(len(values) for _, values in curves) + 1),
        [(label, values) for label, values in curves],
        "Iteration",
        "L1 step error",
    )
    return f"E2: compared {len(rows)} damping factors; plot={FIGURES_DIR.name}"
