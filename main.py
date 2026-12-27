#!/usr/bin/env python3
"""Write the one-line grilled cheese recipe to /output/entry.txt."""

import os

ENTRY = (
    "Spread 15g butter on outsides of 2 brioche slices, fill with 40g "
    "Gruyère + 30g aged cheddar, cook med-low 4 min per side, then fry "
    "15g extra cheddar onto each outer crust 45s per side, rest 1 min."
)


def _write(path: str) -> None:
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY)
    os.chmod(path, 0o644)


def main() -> None:
    # Gate: UTF-8 text, 1-200 characters, one sentence.
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert ENTRY.endswith(".") and ENTRY.count(".") == 1
    try:
        os.makedirs("/output", exist_ok=True)
        _write("/output/entry.txt")
    except OSError:
        # Only fall back when /output itself is unwritable; the scorer
        # path above is the normal, expected destination.
        _write("./entry.txt")


if __name__ == "__main__":
    main()
