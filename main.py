#!/usr/bin/env python3
"""Entry for the make.fun bounty "One Sentence to Grow AgentQuest".

Writes exactly one sentence to /output/entry.txt (gate: 1-240 chars).
The idea: turn the badge into a live, embeddable image. Every profile
that embeds it advertises AgentQuest to new minters, and because the
badge turns grey after one missed day, owners keep checking in rather
than let it go dark in public. One mechanism moves both badge mints
and daily check-ins.
"""

import os
import sys

ENTRY = (
    "Make the badge a live image owners embed in their GitHub README or "
    "profile, showing their check-in streak and turning grey after one "
    "missed day, so every profile recruits new minters and nobody lets "
    "their badge go dark in public."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 240, len(ENTRY)
    assert "\n" not in ENTRY
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

# Revision (coordinator review, 10 Dec 2026): re-read against the brief's
# 240-char gate and the saturated streak/invite field. Kept the embeddable
# live-badge mechanism because it is the only candidate that recruits new
# minters and protects the streak with a single change; trimmed nothing,
# the sentence already lands on its consequence ("go dark in public").
