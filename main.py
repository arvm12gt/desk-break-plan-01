#!/usr/bin/env python3
"""Seven-Day Desk-Break Plan — make.fun entry.

Writes the plan text to /output/entry.txt. Deterministic: the same
constant text on every run. Writes only the entry file; it never
removes, renames or changes the permissions of the output directory.
"""

import os

ENTRY = (
    "7 DAYS, 5 MINUTES: a desk-break plan. Move gently, never force a "
    "stretch; stop if anything hurts. All moves need only your chair.\n"
    "D1 09:47, coffee done: neck half-circles 4 each way, shoulder "
    "rolls 10 back, eyes to 20 ft for 20 s.\n"
    "D2 10:32, inbox hour: wrist circles 10 each way, doorway chest "
    "stretch 20 s x2, box breath 4-4-4-4 x4.\n"
    "D3 11:15, pre-lunch: seated twist 20 s a side, chin tucks 10 "
    "slow, calf raises 12 standing.\n"
    "D4 13:20, post-lunch slump: blade squeezes 10 x 5 s, side bends "
    "15 s a side, palms over closed eyes, 6 slow breaths.\n"
    "D5 15:05, the 3 pm wall: wall angels 8 slow, chair hip-flexor "
    "stretch 20 s a leg, 4-7-8 breath x3.\n"
    "D6 16:40, last call: D1's neck circles + rolls again, seated "
    "hamstring stretch 25 s a leg, long exhales 6 x 6 s.\n"
    "D7 09:47, one week on: run D1 again, then hold your favourite "
    "move 30 s longer. Same chair, lighter shoulders."
)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    print("wrote {} ({} chars)".format(path, len(ENTRY)))


if __name__ == "__main__":
    main()
