from pagerank.datasets import SNAP_FILES, available_snap_datasets, load_snap
from pagerank.power import power_iteration

from .common import ROOT, write_table


def run():
    data_directory = ROOT / "data"
    available = available_snap_datasets(data_directory)
    rows = []
    for name, filename in SNAP_FILES.items():
        if name not in available:
            rows.append({"dataset": name, "status": "not downloaded", "path": filename})
            continue
        graph = load_snap(name, data_directory)
        result = power_iteration(graph, tolerance=1e-8, max_iterations=200)
        rows.append(
            {
                "dataset": name,
                "status": "loaded",
                "nodes": graph.node_count,
                "edges": graph.edge_count,
                "csr_bytes": graph.estimated_csr_bytes,
                "iterations": result.iterations,
                "converged": result.converged,
            }
        )
    write_table("e8_snap", rows)
    found = len(available)
    return f"E8: found {found} of {len(SNAP_FILES)} optional local SNAP datasets"
