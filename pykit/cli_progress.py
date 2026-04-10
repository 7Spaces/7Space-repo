def format_progress(current: int, total: int, width: int = 30) -> str:
    if total <= 0:
        raise ValueError("total must be positive")
    current = max(0, min(current, total))
    ratio = current / total
    filled = int(round(width * ratio))
    bar = "#" * filled + "-" * (width - filled)
    pct = int(ratio * 100)
    return f"[{bar}] {pct:3d}% ({current}/{total})"
SPINNER_FRAMES = ("|", "/", "-", "\\")


def spinner_frame(step: int) -> str:
    return SPINNER_FRAMES[step % len(SPINNER_FRAMES)]
