"""Deterministic graph generators for PageRank experiments."""

from __future__ import annotations

import random

from .graph import CSRGraph


def preferential_attachment(
    node_count: int, edges_per_node: int = 3, seed: int = 42
) -> CSRGraph:
    if node_count < 2 or edges_per_node < 1 or edges_per_node >= node_count:
        raise ValueError("Require node_count >= 2 and 1 <= edges_per_node < node_count")
    rng = random.Random(seed)
    edges = []
    degree_weights = [1] * edges_per_node
    for node in range(edges_per_node):
        edges.append((node, (node + 1) % (edges_per_node + 1)))
    degree_weights = [1] * (edges_per_node + 1)

    for node in range(edges_per_node + 1, node_count):
        targets = set()
        while len(targets) < edges_per_node:
            targets.add(rng.choices(range(node), weights=degree_weights, k=1)[0])
        for target in targets:
            edges.append((node, target))
            degree_weights[target] += 1
        degree_weights.append(edges_per_node)
    return CSRGraph.from_edges(edges, nodes=range(node_count))


def bow_tie_graph(
    cluster_count: int = 4, cluster_size: int = 100, seed: int = 42
) -> CSRGraph:
    if cluster_count < 2 or cluster_size < 2:
        raise ValueError("cluster_count and cluster_size must both be at least 2")
    rng = random.Random(seed)
    edges = []
    for cluster in range(cluster_count):
        start = cluster * cluster_size
        for offset in range(cluster_size):
            node = start + offset
            edges.append((node, start + (offset + 1) % cluster_size))
            edges.append((node, start + (offset + 2) % cluster_size))
        if cluster + 1 < cluster_count:
            edges.append((start + cluster_size - 1, start + cluster_size))
    for _ in range(max(1, cluster_count // 2)):
        source_cluster = rng.randrange(cluster_count)
        target_cluster = (source_cluster + 2) % cluster_count
        source = source_cluster * cluster_size + rng.randrange(cluster_size)
        target = target_cluster * cluster_size + rng.randrange(cluster_size)
        edges.append((source, target))
    return CSRGraph.from_edges(edges, nodes=range(cluster_count * cluster_size))


def six_node_edge_cases() -> CSRGraph:
    """A graph with a transient component, dangling node, and 2-cycle trap."""
    return CSRGraph.from_edges(
        [(0, 1), (0, 2), (1, 2), (1, 5), (2, 0), (2, 3), (3, 4), (4, 3)],
        nodes=range(6),
    )
