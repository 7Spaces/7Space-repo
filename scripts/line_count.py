#!/usr/bin/env python3
from pathlib import Path


def count_lines_by_ext(root: str | Path, exts: set[str] | None = None) -> dict[str, int]:
    totals: dict[str, int] = {}
    for p in Path(root).rglob("*"):
        if not p.is_file():
            continue
        ext = p.suffix.lower()
        if exts is not None and ext not in exts:
            continue
        lines = len(p.read_text(encoding="utf-8", errors="ignore").splitlines())
        totals[ext] = totals.get(ext, 0) + lines
    return totals
