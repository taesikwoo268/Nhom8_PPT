"""Matrix-free operations for the Google matrix."""

from __future__ import annotations

import numpy as np

from .graph import CSRGraph


def google_matvec(
    graph: CSRGraph,
    vector: np.ndarray,
    damping: float = 0.85,
    teleport: np.ndarray | None = None,
) -> np.ndarray:
    """Compute G @ vector without forming the dense rank-one matrix."""
    if not 0 <= damping < 1:
        raise ValueError("damping must be in the range [0, 1)")
    values = np.asarray(vector)
    if values.shape != (graph.node_count,):
        raise ValueError("vector length must equal the number of graph nodes")
    if not np.all(np.isfinite(values)):
        raise ValueError("vector must contain only finite values")
    preference = (
        np.full(graph.node_count, 1.0 / graph.node_count, dtype=values.dtype)
        if teleport is None
        else np.asarray(teleport, dtype=values.dtype)
    )
    if (
        preference.shape != (graph.node_count,)
        or np.any(preference < 0)
        or not np.all(np.isfinite(preference))
    ):
        raise ValueError("teleport must be a nonnegative vector of graph size")
    total = preference.sum()
    if not np.isfinite(total) or total <= 0:
        raise ValueError("teleport must have a positive finite sum")
    preference = preference / total

    dangling_mass = values[graph.dangling].sum()
    return (
        damping * (graph.H @ values)
        + (damping * dangling_mass + (1.0 - damping) * values.sum()) * preference
    )


def hyperlink_matvec(graph: CSRGraph, vector: np.ndarray) -> np.ndarray:
    """Compute the hyperlink transition P @ vector with dangling repair."""
    values = np.asarray(vector, dtype=np.float64)
    if values.shape != (graph.node_count,):
        raise ValueError("vector length must equal the number of graph nodes")
    return graph.H @ values + values[graph.dangling].sum() / graph.node_count
