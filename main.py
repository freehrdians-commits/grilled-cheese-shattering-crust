"""One-line recipe for the perfect grilled cheese sandwich.

The brief asks for exactly one sentence, at most 200 characters, that a
stranger could cook from: the bread, the cheese blend, the fat on the
crust, the low-and-slow timing, and one memorable trick. This program
validates that line (single line, no padding, within the cap) and
writes it as entry.txt under the directory named by
MAKEFUN_OUTPUT_DIR, falling back to /output. Nothing beyond the
standard library is imported, and nothing is read from disk or network.
"""

import os
from pathlib import Path

RECIPE = (
    "Spread mayo on thick sourdough, layer sharp cheddar and mozzarella, "
    "cook low 4 minutes per side, and press once with a warm mug for a "
    "shattering crust."
)
MAX_CHARS = 200


def check_line(line):
    if not line or line != line.strip():
        raise ValueError("blank or padded line")
    if len(line.splitlines()) != 1:
        raise ValueError("more than one line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"recipe runs {len(line)} characters, cap is {MAX_CHARS}"
        )
    return line


def emit(line, folder):
    target = Path(folder)
    target.mkdir(parents=True, exist_ok=True)
    destination = target / "entry.txt"
    destination.write_text(line + "\n", encoding="utf-8")
    return destination


def run():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    emit(check_line(RECIPE), folder)


if __name__ == "__main__":
    run()
