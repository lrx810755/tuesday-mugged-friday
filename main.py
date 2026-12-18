"""Emit the midnight-fridge line for the make.fun entry."""

# Entry length check: 257 characters against the 280-character cap.

from os import environ
from pathlib import Path

MIDNIGHT_LINE = "At 12:47 a.m., standing in one sock, I opened the fridge for water, found Maya's tiramisu guarded by a sticky note — 'DO NOT, saving for Friday' — ate my last plain yogurt like a saint, then recognized the handwriting: Tuesday-me had mugged Friday-me again."


def emit_midnight_line() -> None:
    fridge_output = Path(environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    fridge_output.mkdir(parents=True, exist_ok=True)
    (fridge_output / "entry.txt").write_text(MIDNIGHT_LINE, encoding="utf-8")


if __name__ == "__main__":
    emit_midnight_line()
