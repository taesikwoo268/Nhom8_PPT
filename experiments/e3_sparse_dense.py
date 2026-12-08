"""E3: dense versus CSR cost of the same Google-matrix multiplication.

Both branches perform ``STEPS`` plain matrix-vector products from the same
uniform start vector, with no per-step normalization or error computation:

* dense: ``x <- G @ x`` with ``G`` built once as an ``N x N`` array;
* sparse: ``x <- google_matvec(graph, x)`` on the CSR hyperlink matrix.

The cost of building the dense matrix is timed separately, so that the
multiplication times compare like with like. Every time is the median of
``REPEATS`` runs after one untimed warm-up run.
"""

import numpy as np

from pagerank.generators import preferential_attachment
from pagerank.google import google_matvec
from pagerank.theory_checks import dense_google

from .common import write_table
from .measure import repeat_timing, write_environment

SIZES = (100, 500, 1000, 2000, 5000)
STEPS = 10
DAMPING = 0.85
SEED = 17
REPEATS = 15


def build_dense_google(graph, damping: float = DAMPING) -> np.ndarray:
    """Return the dense Google matrix using vectorized NumPy operations.

    ``G = d (H + (1/N) 1 z^T) + (1 - d)/N 1 1^T``, where ``z`` marks dangling
    nodes. Equivalent to ``theory_checks.dense_google`` but O(N^2) to build.
    """
    size = graph.node_count
    matrix = graph.H.toarray()
    matrix += graph.dangling.astype(np.float64)[None, :] / size
    matrix *= damping
    matrix += (1.0 - damping) / size
    return matrix


def dense_steps(dense: np.ndarray, start: np.ndarray) -> np.ndarray:
    vector = start
    for _ in range(STEPS):
        vector = dense @ vector
    return vector


def sparse_steps(graph, start: np.ndarray) -> np.ndarray:
    vector = start
    for _ in range(STEPS):
        vector = google_matvec(graph, vector, DAMPING)
    return vector


def run():
    reference_graph = preferential_attachment(100, seed=SEED)
    if not np.allclose(
        build_dense_google(reference_graph), dense_google(reference_graph), atol=1e-14
    ):
        raise RuntimeError("build_dense_google disagrees with theory_checks.dense_google")

    rows = []
    for size in SIZES:
        graph = preferential_attachment(size, seed=SEED)
        start = np.full(size, 1.0 / size)

        build = repeat_timing(lambda: build_dense_google(graph), REPEATS)
        dense = build_dense_google(graph)
        dense_time = repeat_timing(lambda: dense_steps(dense, start), REPEATS)
        sparse_time = repeat_timing(lambda: sparse_steps(graph, start), REPEATS)
        difference = float(np.abs(dense_steps(dense, start) - sparse_steps(graph, start)).sum())

        rows.append(
            {
                "nodes": size,
                "edges": graph.edge_count,
                "dense_matrix_bytes": dense.nbytes,
                "csr_bytes": graph.estimated_csr_bytes,
                "memory_ratio_dense_over_csr": dense.nbytes / graph.estimated_csr_bytes,
                "dense_build_median_seconds": build["median"],
                "dense_10_steps_median_seconds": dense_time["median"],
                "dense_10_steps_stdev_seconds": dense_time["stdev"],
                "sparse_10_steps_median_seconds": sparse_time["median"],
                "sparse_10_steps_stdev_seconds": sparse_time["stdev"],
                "time_ratio_dense_over_sparse": dense_time["median"] / sparse_time["median"],
                "l1_difference": difference,
                "repeats": REPEATS,
            }
        )
        del dense
    write_table("e3_sparse_dense", rows)
    write_environment()
    return (
        f"E3: dense vs CSR, {STEPS} steps, N in {SIZES}, "
        f"median of {REPEATS} runs; environment saved"
    )
