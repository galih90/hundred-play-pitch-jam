#!/usr/bin/env python3
"""Night Market Drift — make.fun "The Hundred-Play Pitch Jam" entry.

Writes one four-line pitch for an original, highly replayable game to
``<output_dir>/entry.txt``. The output directory is taken from the
``MAKEFUN_OUTPUT_DIR`` environment variable and defaults to ``/output``.

The program is fully deterministic: it always writes the exact same
bytes, so two runs produce byte-identical files.
"""

import os
import sys

# The pitch: exactly four lines (Name, Hook, Core loop, Why replay),
# at most 120 words / 800 characters, plain text. Written for this
# bounty by galih90. The hook is one sentence; the replay line names
# concretely what changes between runs (twelve cities, each with its
# own regulars, banned ingredients, weather and festivals) and what
# carries over to pull the player back (stall upgrades, secret
# recipes, the regulars' gossip).
ENTRY = (
    "Name: Night Market Drift\n"
    "Hook: You run the only food stall in a floating night market that "
    "drifts to a new city every night, and the crowd decides what your "
    "food is worth.\n"
    "Core loop: In the first 30 seconds you pick three ingredients, "
    "light your wok, and serve your first customer before their "
    "patience lantern burns out.\n"
    "Why replay: Each night docks in one of twelve cities, each with "
    "its own regulars, banned ingredients, weather, and festivals, "
    "while your stall upgrades, secret recipes, and the regulars' "
    "gossip carry over, so no two nights ever cook the same."
)


def main() -> int:
    # Self-check against the bounty gate: UTF-8 text of 1-800
    # characters, not only whitespace; exactly four lines; at most
    # 120 words. Fail loudly instead of writing an invalid entry.
    lines = ENTRY.split("\n")
    if len(lines) != 4:
        raise SystemExit("entry must be exactly four lines")
    labels = ("Name:", "Hook:", "Core loop:", "Why replay:")
    if not all(line.startswith(label) for line, label in zip(lines, labels)):
        raise SystemExit("entry lines must be labelled Name/Hook/Core loop/Why replay")
    if lines[1].count(".") != 1:
        raise SystemExit("hook must be exactly one sentence")
    if not 1 <= len(ENTRY) <= 800 or not ENTRY.strip():
        raise SystemExit("entry fails the 1-800 character gate")
    if len(ENTRY.split()) > 120:
        raise SystemExit("entry exceeds 120 words")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
