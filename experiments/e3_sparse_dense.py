import time

import numpy as np

from pagerank.generators import preferential_attachment
from pagerank.power import power_iteration
from pagerank.theory_checks import dense_google

from .common import write_table


def run():
    rows = []
    for size in (100, 500, 1000):
        graph = preferential_attachment(size, seed=17)
        start = time.perf_counter()
        dense = dense_google(graph)
        dense_result = np.full(size, 1.0 / size)
        for _ in range(10):
            dense_result = dense @ dense_result
        dense_seconds = time.perf_counter() - start

        start = time.perf_counter()
        sparse_result = power_iteration(graph, max_iterations=10, tolerance=1e-30)
        sparse_seconds = time.perf_counter() - start
        rows.append(
            {
                "nodes": size,
                "edges": graph.edge_count,
                "dense_matrix_bytes": dense.nbytes,
                "csr_bytes": graph.estimated_csr_bytes,
                "dense_10_steps_seconds": dense_seconds,
                "sparse_10_steps_seconds": sparse_seconds,
                "l1_difference": float(np.abs(dense_result - sparse_result.vector).sum()),
            }
        )
    write_table("e3_sparse_dense", rows)
    return f"E3: dense/CSR measured on {len(rows)} graph sizes"
