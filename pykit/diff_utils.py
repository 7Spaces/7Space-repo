from typing import Any


def diff_dicts(old: dict[str, Any], new: dict[str, Any]) -> dict[str, Any]:
    added = {k: new[k] for k in new if k not in old}
    removed = {k: old[k] for k in old if k not in new}
    changed = {
        k: {"old": old[k], "new": new[k]}
        for k in old
        if k in new and old[k] != new[k]
    }
    return {"added": added, "removed": removed, "changed": changed}
import difflib


def text_diff(a: str, b: str, fromfile: str = "a", tofile: str = "b") -> str:
    if a == b:
        return ""
    lines = difflib.unified_diff(
        a.splitlines(keepends=True),
        b.splitlines(keepends=True),
        fromfile=fromfile,
        tofile=tofile,
    )
    return "".join(lines)
