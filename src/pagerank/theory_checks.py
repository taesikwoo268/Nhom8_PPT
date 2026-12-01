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
    dominant_index = int(np.argmax(np.abs(values)))
    vector = np.real_if_close(vectors[:, dominant_index]).real
    vector = np.abs(vector)
    vector /= vector.sum()
    return values, vector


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
