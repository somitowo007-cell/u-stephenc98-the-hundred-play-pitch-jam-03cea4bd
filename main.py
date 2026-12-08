"""Spin Cycle Spirits: a four-line game pitch for The Hundred-Play Pitch Jam.

The program writes exactly four lines to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt): Name, Hook (one sentence),
Core loop (the first 30 seconds), Why replay. Plain text, at most
120 words and 800 characters, at least 1 character (the gate's range).
Standard library only, no network, deterministic, no model calls.
"""

import os
from pathlib import Path

LINES = [
    "Spin Cycle Spirits",
    "You run the only laundromat for ghosts, and every stained sheet you wash reveals the unfinished business keeping its owner from moving on.",
    "In the first thirty seconds a dripping ghost hands you a sheet, you read its stain, pick a cycle, and watch a memory surface in the suds as the drum spins.",
    "Every run deals a new queue of ghosts with procedurally stained sheets, eras, and regrets, and each completed soul unlocks a new machine and a detergent that changes what the next night's stains can reveal.",
]


def main():
    text = "\n".join(LINES) + "\n"
    assert len(LINES) == 4, "entry must be exactly four lines"
    assert len(text.split()) <= 120, "entry must be at most 120 words"
    assert len(text) <= 800, "entry must be at most 800 characters"
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
