"""Local SNAP dataset discovery and loading helpers."""

from __future__ import annotations

from pathlib import Path
from typing import Dict

from .graph import CSRGraph, load_edge_list

SNAP_FILES = {
    "wiki-Vote": "Wiki-Vote.txt.gz",
    "web-Stanford": "web-Stanford.txt.gz",
    "web-NotreDame": "web-NotreDame.txt.gz",
    "web-Google": "web-Google.txt.gz",
}


def available_snap_datasets(directory: Path) -> Dict[str, Path]:
    directory = Path(directory)
    return {
        name: directory / filename
        for name, filename in SNAP_FILES.items()
        if (directory / filename).is_file()
    }


def load_snap(name: str, directory: Path) -> CSRGraph:
    if name not in SNAP_FILES:
        raise ValueError(f"Unknown SNAP dataset: {name}")
    path = Path(directory) / SNAP_FILES[name]
    if not path.is_file():
        raise FileNotFoundError(f"SNAP file not found: {path}")
    return load_edge_list(path)
