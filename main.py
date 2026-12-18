"""Last-cookie excuse entry: mercy, so nobody else is the villain."""

from os import environ
from pathlib import Path

# The twist is selfless framing: eating it becomes a kindness,
# and "villain" lands last where the laugh should.
LINE = (
    "I ate the last Christmas cookie out of mercy, "
    "so nobody else had to be the villain."
)
MAX_CHARS = 120


def entry_text() -> str:
    """Validate the gate and brief locally, then add a newline."""
    if "\n" in LINE or not LINE.strip():
        raise ValueError("entry must be a single non-blank line")
    if len(LINE) > MAX_CHARS:
        raise ValueError(f"entry is {len(LINE)} chars; gate is {MAX_CHARS}")
    if "last Christmas cookie" not in LINE:
        raise ValueError("the excuse must name the last Christmas cookie")
    return f"{LINE}\n"


def emit() -> Path:
    folder = Path(environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(entry_text(), encoding="utf-8")
    return target


if __name__ == "__main__":
    emit()
