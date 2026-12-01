import time

from pagerank.generators import preferential_attachment
from pagerank.power import power_iteration

from .common import write_table


def run():
    rows = []
    for size in (500, 2000, 10000, 50000):
        graph = preferential_attachment(size, seed=29)
        start = time.perf_counter()
        result = power_iteration(graph, tolerance=1e-8, max_iterations=200)
        rows.append(
            {
                "nodes": size,
                "edges": graph.edge_count,
                "dangling_nodes": int(graph.dangling.sum()),
                "csr_bytes": graph.estimated_csr_bytes,
                "iterations": result.iterations,
                "converged": result.converged,
                "seconds": time.perf_counter() - start,
            }
        )
    write_table("e7_scaling", rows)
    return "E7: PA graphs benchmarked from 500 to 50,000 nodes"
