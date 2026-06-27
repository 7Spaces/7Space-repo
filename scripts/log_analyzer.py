#!/usr/bin/env python3
from collections import Counter
from pathlib import Path
import re

LEVEL_RE = re.compile(r"\b(DEBUG|INFO|WARN|WARNING|ERROR|CRITICAL)\b")


def summarize_log(path: str | Path) -> dict[str, int]:
    counts: Counter[str] = Counter()
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        m = LEVEL_RE.search(line)
        if m:
            counts[m.group(1)] += 1
    return dict(counts)
