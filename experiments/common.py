"""Shared result-writing and plotting helpers for experiments."""

from __future__ import annotations

import csv
from pathlib import Path
from typing import Dict, Iterable, List

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
TABLES = ROOT / "results" / "tables"
FIGURES = ROOT / "results" / "figures"


def write_table(name: str, rows: List[Dict[str, object]]) -> Path:
    TABLES.mkdir(parents=True, exist_ok=True)
    path = TABLES / f"{name}.csv"
    columns = list(rows[0]) if rows else ["status"]
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=columns)
        writer.writeheader()
        writer.writerows(rows)
    return path


def save_line_plot(name: str, x: Iterable[float], series, xlabel: str, ylabel: str):
    FIGURES.mkdir(parents=True, exist_ok=True)
    figure, axis = plt.subplots()
    for label, y in series:
        values = list(y)
        axis.plot(list(x)[: len(values)], values, marker="o", label=label)
    axis.set_xlabel(xlabel)
    axis.set_ylabel(ylabel)
    axis.grid(True, alpha=0.3)
    if len(series) > 1:
        axis.legend()
    figure.tight_layout()
    path = FIGURES / f"{name}.png"
    figure.savefig(path, dpi=150)
    plt.close(figure)
    return path
