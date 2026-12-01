"""Ranking and probability-vector comparison metrics."""

from __future__ import annotations

from typing import Sequence

import numpy as np
from scipy.stats import kendalltau, spearmanr


def l1_distance(left: Sequence[float], right: Sequence[float]) -> float:
    return float(np.abs(np.asarray(left) - np.asarray(right)).sum())


def spearman_correlation(left: Sequence[float], right: Sequence[float]) -> float:
    return float(spearmanr(left, right).statistic)


def kendall_correlation(left: Sequence[float], right: Sequence[float]) -> float:
    return float(kendalltau(left, right).statistic)


def top_k_overlap(left: Sequence[float], right: Sequence[float], k: int) -> int:
    if k < 1:
        raise ValueError("k must be positive")
    a = set(np.argsort(np.asarray(left))[-k:])
    b = set(np.argsort(np.asarray(right))[-k:])
    return len(a & b)
