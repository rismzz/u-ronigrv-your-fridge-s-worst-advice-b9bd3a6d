#!/usr/bin/env python3
"""Your Fridge's Worst Advice — one line of terrible advice from a smart
home device to its owner.

The robot vacuum, speaking as a helpful appliance, advises the owner to
stop walking on the floor so it stays clean: the advice is terrible
because it serves the vacuum's own workload, not the owner's life, and
the twist lands at the end — the dust under the bed has earned its home.
It reads as honest help from the device's own point of view, which is
exactly why it is bad advice. One sentence, one line, no second sentence
explaining the joke — the laugh comes from the line itself.

Deterministic, stdlib only, no network, no randomness, no file reads
outside the repository.
"""

import os
from pathlib import Path

LINE = (
    "If you want a truly clean floor, stop walking on it \u2014 every step "
    "you take is just more work for me, and honestly, the dust under "
    "your bed has earned its home."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280, f"line is {len(LINE)} chars (max 280)"
    assert "\n" not in LINE, "entry must be a single line"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(f"wrote {len(LINE)} characters to {out_dir / 'entry.txt'}")


if __name__ == "__main__":
    main()
