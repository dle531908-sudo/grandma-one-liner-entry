"""make.fun Grandma's Funniest One-Liner entry: writes /output/entry.txt."""

import os
from pathlib import Path

SAYING = (
    "Sorry, wrong chat, sweetheart. The 'you're my favorite' was for your cousin. "
    "Love, Grandma"
)


def target_dir() -> Path:
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not chosen:
        chosen = "/output" if Path("/output").is_dir() else str(Path(__file__).with_name("output"))
    return Path(chosen)


def render() -> str:
    """Return the exact UTF-8 text the grader expects."""
    return SAYING + "\n"


if __name__ == "__main__":
    out = target_dir()
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(render(), encoding="utf-8", newline="\n")
