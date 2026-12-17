#!/usr/bin/env python3
"""Your Pillow Texts You at Midnight — make.fun bounty entry.

Writes one line (1-140 characters, ending with a period) in the
pillow's voice to /output/entry.txt.

Three candidates were compared against the judge's criteria
(pillow voice, comic timing, freshness; funny matters most):

A. "u up? Your skull has been grinding my left corner for three
   hours and I can hear every thought about that text you should
   not send." Specific and very midnight, but the joke explains
   itself for too long before landing. Rejected.
B. "I am not saying flip me, but the cold side filed a noise
   complaint about your snoring directly into my seams." The cold
   side is a fresh pillow-only detail, yet snoring is the generic
   sleep joke everyone reaches for. Runner-up; the first draft
   shipped this line, then it was revised away.
C. A midnight relationship text — "We need to talk." — followed by
   an escalating charge sheet only a pillow could file: drooled
   on, punched twice, then cuddled like an ex who finally texted
   back. Three visual beats, the last one twists, and every word
   is something a pillow physically endures. Picked in revision:
   it opens like the dreaded 12 a.m. text, withholds the punchline
   to the final clause, and needs no setup a judge must decode.
"""

import os

ENTRY = (
    "We need to talk. You drooled on me, punched me twice, then "
    "cuddled me like the ex who finally texted back."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    assert "\n" not in ENTRY
    assert ENTRY.endswith(".")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)
    print(f"[{len(ENTRY)} characters]")


if __name__ == "__main__":
    main()
