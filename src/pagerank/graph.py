"""Directed graph input and sparse hyperlink matrix construction."""

from __future__ import annotations

import csv
import gzip
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable, Sequence, Tuple

import numpy as np
from scipy.sparse import csr_matrix


@dataclass(frozen=True)
class CSRGraph:
    """Column-stochastic hyperlink matrix in CSR storage (target, source)."""

    nodes: Tuple[str, ...]
    H: csr_matrix
    dangling: np.ndarray

    @classmethod
    def from_edges(
        cls, edges: Iterable[Tuple[object, object]], nodes: Iterable[object] = ()
    ) -> "CSRGraph":
        labels = {str(node) for node in nodes}
        unique_edges = set()
        for source, target in edges:
            source_label, target_label = str(source), str(target)
            labels.add(source_label)
            labels.add(target_label)
            unique_edges.add((source_label, target_label))
        if not labels:
            raise ValueError("The graph must contain at least one node")

        node_labels = tuple(sorted(labels))
        index = {label: position for position, label in enumerate(node_labels)}
        outdegree = np.zeros(len(node_labels), dtype=np.int64)
        for source, _ in unique_edges:
            outdegree[index[source]] += 1

        rows, columns, values = [], [], []
        for source, target in sorted(unique_edges):
            source_index, target_index = index[source], index[target]
            rows.append(target_index)
            columns.append(source_index)
            values.append(1.0 / outdegree[source_index])

        matrix = csr_matrix(
            (values, (rows, columns)),
            shape=(len(node_labels), len(node_labels)),
            dtype=np.float64,
        )
        return cls(node_labels, matrix, outdegree == 0)

    @property
    def node_count(self) -> int:
        return len(self.nodes)

    @property
    def edge_count(self) -> int:
        return int(self.H.nnz)

    @property
    def estimated_csr_bytes(self) -> int:
        return int(self.H.data.nbytes + self.H.indices.nbytes + self.H.indptr.nbytes)


def load_edge_list(path: Path) -> CSRGraph:
    """Read CSV or SNAP-style whitespace edge lists, including .gz files."""
    path = Path(path)
    opener = gzip.open if path.suffix.casefold() == ".gz" else open
    edges = []
    with opener(path, "rt", encoding="utf-8-sig", newline="") as stream:
        if path.suffix.casefold() == ".csv":
            rows = csv.reader(stream)
            for line_number, row in enumerate(rows, start=1):
                if not row or all(not cell.strip() for cell in row):
                    continue
                first_two = [cell.strip().casefold() for cell in row[:2]]
                if not edges and first_two in (["source", "target"], ["from", "to"]):
                    continue
                if len(row) != 2:
                    raise ValueError(f"CSV line {line_number} must have two columns")
                source, target = (cell.strip() for cell in row)
                if not source or not target:
                    raise ValueError(f"CSV line {line_number} has an empty node")
                edges.append((source, target))
        else:
            for line_number, line in enumerate(stream, start=1):
                content = line.strip()
                if not content or content.startswith("#"):
                    continue
                columns = content.split()
                if len(columns) < 2:
                    raise ValueError(f"Edge-list line {line_number} must have two nodes")
                edges.append((columns[0], columns[1]))
    if not edges:
        raise ValueError("The edge list contains no edges")
    return CSRGraph.from_edges(edges)
