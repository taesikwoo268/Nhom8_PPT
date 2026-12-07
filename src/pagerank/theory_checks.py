"""Small-graph spectral and error-bound checks."""

from __future__ import annotations

import numpy as np

from .google import google_matvec
from .graph import CSRGraph


def dense_google(graph: CSRGraph, damping: float = 0.85) -> np.ndarray:
    """Materialize the Google matrix for small reference problems only."""
    size = graph.node_count
    preference = np.full(size, 1.0 / size)
    return np.column_stack(
        [google_matvec(graph, np.eye(size)[:, column], damping) for column in range(size)]
    )


def eigen_reference(graph: CSRGraph, damping: float = 0.85) -> tuple[np.ndarray, np.ndarray]:
    """Return eigenvalues and normalized dominant right eigenvector."""
    values, vectors = np.linalg.eig(dense_google(graph, damping))
    # For a stochastic matrix the PageRank eigenvalue is the one closest to 1.
    dominant_index = int(np.argmin(np.abs(values - 1.0)))
    vector = np.real_if_close(vectors[:, dominant_index]).real
    vector = np.abs(vector)
    vector /= vector.sum()
    return values, vector


def residual_l1(
    graph: CSRGraph,
    vector: np.ndarray,
    damping: float = 0.85,
    teleport: np.ndarray | None = None,
) -> float:
    """Return ``||Gx - x||_1`` for a candidate PageRank vector."""
    values = np.asarray(vector, dtype=np.float64)
    if values.shape != (graph.node_count,):
        raise ValueError("vector length must equal the number of graph nodes")
    if not np.all(np.isfinite(values)):
        raise ValueError("vector must contain only finite values")
    return float(np.abs(google_matvec(graph, values, damping, teleport) - values).sum())


def spectral_bound(damping: float, iterations: int, initial_error: float = 2.0) -> float:
    """Return the a-priori L1 contraction bound ``d**k * initial_error``."""
    if not 0 <= damping < 1:
        raise ValueError("damping must be in the range [0, 1)")
    if iterations < 0:
        raise ValueError("iterations must be nonnegative")
    if not np.isfinite(initial_error) or initial_error < 0:
        raise ValueError("initial_error must be finite and nonnegative")
    return float(initial_error * damping**iterations)


def posterior_error_bound(damping: float, step_delta: float) -> float:
    """Contraction-based bound ||x_k-x*||_1 <= d/(1-d) * ||x_k-x_{k-1}||_1."""
    if not 0 <= damping < 1:
        raise ValueError("damping must be in the range [0, 1)")
    if step_delta < 0:
        raise ValueError("step_delta must be nonnegative")
    return damping * step_delta / (1.0 - damping)


def condition_number_google_system(graph: CSRGraph, damping: float = 0.85) -> float:
    """Compute kappa_1(I-dP) for the dangling-corrected transition matrix."""
    size = graph.node_count
    dangling_correction = (
        np.full((size, 1), 1.0 / size) @ graph.dangling.astype(np.float64)[None, :]
    )
    transition = graph.H.toarray() + dangling_correction
    system = np.eye(size) - damping * transition
    return float(np.linalg.cond(system, 1))
