"""Sparse linear-system solvers for the PageRank fixed-point equation."""

from __future__ import annotations

from dataclasses import dataclass
from typing import List

import numpy as np
from scipy.sparse import diags, eye
from scipy.sparse.linalg import gmres

from .graph import CSRGraph


@dataclass
class SolverResult:
    vector: np.ndarray
    iterations: int
    converged: bool
    residuals: List[float]


def solve_jacobi(
    graph: CSRGraph, damping: float = 0.85, tolerance: float = 1e-10,
    max_iterations: int = 1000,
) -> SolverResult:
    _validate_controls(tolerance, max_iterations)
    matrix, rhs = _system(graph, damping)
    diagonal = matrix.diagonal()
    if np.any(diagonal == 0):
        raise ValueError("Jacobi iteration requires a nonzero diagonal")
    remainder = matrix - diags(diagonal, format="csr")
    vector = np.zeros(graph.node_count)
    residuals = []
    for iteration in range(1, max_iterations + 1):
        updated = (rhs - remainder @ vector) / diagonal
        residual = float(np.linalg.norm(matrix @ updated - rhs, ord=1))
        residuals.append(residual)
        vector = updated
        if residual <= tolerance:
            return _solver_result(vector, iteration, True, residuals)
    return _solver_result(vector, max_iterations, False, residuals)


def solve_gauss_seidel(
    graph: CSRGraph, damping: float = 0.85, tolerance: float = 1e-10,
    max_iterations: int = 1000,
) -> SolverResult:
    _validate_controls(tolerance, max_iterations)
    matrix, rhs = _system(graph, damping)
    diagonal = matrix.diagonal()
    if np.any(diagonal == 0):
        raise ValueError("Gauss-Seidel iteration requires a nonzero diagonal")
    vector = np.zeros(graph.node_count)
    residuals = []
    for iteration in range(1, max_iterations + 1):
        for row in range(graph.node_count):
            start, end = matrix.indptr[row], matrix.indptr[row + 1]
            columns, values = matrix.indices[start:end], matrix.data[start:end]
            off_diagonal = columns != row
            vector[row] = (
                rhs[row] - values[off_diagonal] @ vector[columns[off_diagonal]]
            ) / diagonal[row]
        residual = float(np.linalg.norm(matrix @ vector - rhs, ord=1))
        residuals.append(residual)
        if residual <= tolerance:
            return _solver_result(vector, iteration, True, residuals)
    return _solver_result(vector, max_iterations, False, residuals)


def solve_gmres(
    graph: CSRGraph, damping: float = 0.85, tolerance: float = 1e-10,
    max_iterations: int = 1000,
) -> SolverResult:
    _validate_controls(tolerance, max_iterations)
    matrix, rhs = _system(graph, damping)
    residuals = []
    vector, info = gmres(
        matrix,
        rhs,
        rtol=tolerance,
        atol=0.0,
        maxiter=max_iterations,
        callback=lambda residual: residuals.append(float(residual)),
        callback_type="pr_norm",
    )
    residual = float(np.linalg.norm(matrix @ vector - rhs, ord=1))
    converged = info == 0 and residual <= tolerance
    if not residuals or residuals[-1] != residual:
        residuals.append(residual)
    return _solver_result(vector, len(residuals), converged, residuals)


def _system(graph: CSRGraph, damping: float):
    if not np.isfinite(damping) or not 0 <= damping < 1:
        raise ValueError("damping must be finite and in the range [0, 1)")
    if graph.node_count == 0:
        raise ValueError("The graph must contain at least one node")
    matrix = eye(graph.node_count, format="csr") - damping * graph.H
    rhs = np.full(graph.node_count, (1.0 - damping) / graph.node_count)
    return matrix.tocsr(), rhs


def _validate_controls(tolerance: float, max_iterations: int) -> None:
    if not np.isfinite(tolerance) or tolerance <= 0:
        raise ValueError("tolerance must be a finite positive number")
    if max_iterations < 1:
        raise ValueError("max_iterations must be at least 1")


def _solver_result(vector, iterations, converged, residuals):
    total = float(vector.sum())
    normalized = vector / total if total else vector
    return SolverResult(normalized, iterations, converged, residuals)
