#!/usr/bin/env python3
from pathlib import Path
from pykit.config_loader import load_env_file


def compare_env_files(left: str | Path, right: str | Path) -> dict[str, list[str]]:
    a = load_env_file(left)
    b = load_env_file(right)
    return {
        "only_left": sorted(k for k in a if k not in b),
        "only_right": sorted(k for k in b if k not in a),
        "different": sorted(k for k in a if k in b and a[k] != b[k]),
    }
