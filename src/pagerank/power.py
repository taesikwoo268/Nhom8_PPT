"""Power iteration for PageRank."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List, Optional

import numpy as np

from .google import google_matvec
from .graph import CSRGraph


@dataclass
class PageRankResult:
    scores: Dict[str, float]
    iterations: int
    converged: bool
    errors: List[float]
    vector: np.ndarray


def power_iteration(
    graph: CSRGraph,
    damping: float = 0.85,
    tolerance: float = 1e-8,
    max_iterations: int = 100,
    initial: Optional[np.ndarray] = None,
    dtype: type = np.float64,
) -> PageRankResult:
    """Compute PageRank and stop when the successive-vector L1 error is small."""
    if graph.node_count == 0:
        raise ValueError("The graph must contain at least one node")
    if not np.isfinite(damping) or not 0 <= damping < 1:
        raise ValueError("damping must be finite and in the range [0, 1)")
    if not np.isfinite(tolerance) or tolerance <= 0:
        raise ValueError("tolerance must be a finite positive number")
    if max_iterations < 1:
        raise ValueError("max_iterations must be at least 1")
    if initial is None:
        vector = np.full(graph.node_count, 1.0 / graph.node_count, dtype=dtype)
    else:
        vector = np.asarray(initial, dtype=dtype).copy()
        if vector.shape != (graph.node_count,) or np.any(vector < 0):
            raise ValueError("initial must be a nonnegative vector of graph size")
        total = vector.sum(dtype=np.float64)
        if not np.isfinite(total) or total <= 0:
            raise ValueError("initial must have a positive finite sum")
        vector /= total

    compute_graph = (
        graph
        if graph.H.dtype == np.dtype(dtype)
        else CSRGraph(graph.nodes, graph.H.astype(dtype), graph.dangling)
    )
    errors = []
    for iteration in range(1, max_iterations + 1):
        updated = np.asarray(
            google_matvec(compute_graph, vector, damping), dtype=dtype
        )
        updated /= updated.sum(dtype=np.float64)
        error = float(np.abs(updated.astype(np.float64) - vector).sum())
        errors.append(error)
        vector = updated
        if error <= tolerance:
            return _result(graph, vector, iteration, True, errors)
    return _result(graph, vector, max_iterations, False, errors)


def _result(graph, vector, iterations, converged, errors):
    scores = {node: float(vector[i]) for i, node in enumerate(graph.nodes)}
    return PageRankResult(scores, iterations, converged, errors, vector.copy())
