#!/usr/bin/env python3
"""The First $1,000 Playbook — writes one short, concrete plan to /output/entry.txt.

The plan is baked in as a constant: the grader sandbox has no network.
Gate: entry.txt must be UTF-8 text of 1 to 900 characters, not only whitespace.
"""

import os
import sys

ENTRY = (
    "Day 1: pick one offer — your agent writes and sends 50 cold emails a day "
    "for local gyms, dentists and salons, $250 per client for a week of outreach. "
    "Cost to start: $0, free tiers only. "
    "Day 2: the agent finds 200 local businesses, pulls each owner's email, "
    "and drafts a 3-line pitch offering 5 booked calls. "
    "Day 3-4: send 50 a day; expect 10 replies, 3 calls, 1 yes — allow 2 no-shows "
    "and half the replies to ghost. "
    "Day 5: the client pays $250 by card link before work starts (about $7 in card "
    "fees), and the agent runs the campaign. "
    "Day 6-7: land 3 more clients the same way — 4 x $250 = $1,000. "
    "First action today: list 20 gyms near you and let the agent draft the first pitch."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    text = ENTRY.strip()
    if not (1 <= len(text) <= 900):
        print(f"entry is {len(text)} chars, must be 1-900", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"wrote {path} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
