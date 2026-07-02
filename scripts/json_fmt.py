#!/usr/bin/env python3
import json
from pathlib import Path


def format_json_file(path: str | Path, indent: int = 2) -> str:
    p = Path(path)
    data = json.loads(p.read_text(encoding="utf-8"))
    formatted = json.dumps(data, indent=indent, sort_keys=True, ensure_ascii=False) + "\n"
    p.write_text(formatted, encoding="utf-8")
    return formatted
