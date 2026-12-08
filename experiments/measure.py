"""Repeated timing and machine/environment metadata for experiments."""

from __future__ import annotations

import ctypes
import os
import platform
import statistics
import sys
import time
from pathlib import Path
from typing import Callable, Dict, List, Optional

import matplotlib
import numpy as np
import scipy

from .common import write_table


def repeat_timing(
    function: Callable[[], object], repeats: int = 15, warmup: int = 1
) -> Dict[str, float]:
    """Time ``function`` several times and summarize the samples.

    ``warmup`` untimed calls run first so that one-off costs (imports, caches,
    memory allocation) are not counted in the samples.
    """
    if repeats < 1:
        raise ValueError("repeats must be at least 1")
    if warmup < 0:
        raise ValueError("warmup must be nonnegative")
    for _ in range(warmup):
        function()
    samples: List[float] = []
    for _ in range(repeats):
        start = time.perf_counter()
        function()
        samples.append(time.perf_counter() - start)
    return {
        "median": statistics.median(samples),
        "minimum": min(samples),
        "stdev": statistics.stdev(samples) if repeats > 1 else 0.0,
        "repeats": repeats,
    }


def _total_memory_bytes() -> Optional[int]:
    try:
        if sys.platform == "win32":

            class MemoryStatus(ctypes.Structure):
                _fields_ = [
                    ("dwLength", ctypes.c_ulong),
                    ("dwMemoryLoad", ctypes.c_ulong),
                    ("ullTotalPhys", ctypes.c_ulonglong),
                    ("ullAvailPhys", ctypes.c_ulonglong),
                    ("ullTotalPageFile", ctypes.c_ulonglong),
                    ("ullAvailPageFile", ctypes.c_ulonglong),
                    ("ullTotalVirtual", ctypes.c_ulonglong),
                    ("ullAvailVirtual", ctypes.c_ulonglong),
                    ("ullAvailExtendedVirtual", ctypes.c_ulonglong),
                ]

            status = MemoryStatus()
            status.dwLength = ctypes.sizeof(MemoryStatus)
            if ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(status)):
                return int(status.ullTotalPhys)
            return None
        return int(os.sysconf("SC_PAGE_SIZE") * os.sysconf("SC_PHYS_PAGES"))
    except (AttributeError, OSError, ValueError):
        return None


def _processor_name() -> str:
    try:
        if sys.platform == "win32":
            import winreg

            key_path = r"HARDWARE\DESCRIPTION\System\CentralProcessor\0"
            with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, key_path) as key:
                return str(winreg.QueryValueEx(key, "ProcessorNameString")[0]).strip()
        cpuinfo = Path("/proc/cpuinfo")
        if cpuinfo.exists():
            for line in cpuinfo.read_text(encoding="utf-8").splitlines():
                if line.startswith("model name"):
                    return line.split(":", 1)[1].strip()
    except (OSError, ImportError):
        pass
    return platform.processor() or "unknown"


def environment_rows() -> List[Dict[str, object]]:
    """Describe the Python, library and machine configuration of this run."""
    memory = _total_memory_bytes()
    items = {
        "python": platform.python_version(),
        "python_implementation": platform.python_implementation(),
        "numpy": np.__version__,
        "scipy": scipy.__version__,
        "matplotlib": matplotlib.__version__,
        "platform": platform.platform(),
        "machine": platform.machine(),
        "processor": _processor_name(),
        "logical_cpus": os.cpu_count(),
        "total_memory_gib": round(memory / 2**30, 2) if memory else "unknown",
        "timer": "time.perf_counter",
        "timer_resolution_seconds": time.get_clock_info("perf_counter").resolution,
    }
    return [{"item": name, "value": value} for name, value in items.items()]


def write_environment() -> Path:
    """Save the environment description to results/tables/environment.csv."""
    return write_table("environment", environment_rows())
