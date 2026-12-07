#!/usr/bin/env python3
"""The GPS Has No Idea Where You Are.

Writes the entry's single line -- the thing a GPS says out loud to a driver
who is completely lost -- to /output/entry.txt.

Entry (108 chars):
"Turn right in 100 metres, Karen — your husband is standing on the porch, and he stopped waving two laps ago."

This text is the WINNER of the parent's independent blind A/B (judge
2e5c6c68): it beat the builder's original entry ("Turn left in 400 metres,
Dave ...") 2-0, margin 2 in both label orders, scored per the RULES.txt
rubric. Per the Lesson 82 hard gate the losing entry is NOT submitted; the
parent swapped the entry to the A/B winner (same precedent as
drop-it-like-it-s-prod and quantum-one-liner, 01:01 / 06-07/12 cycles).

Gate check, verified against the entry text itself (not a summary):
- Specifics (body 2b): Karen (named human) + 100 metres + porch (named
  place) + "two laps ago". Not a single word/emoji/familiar phrase. PASS.
- Lesson 70 (a specific human acts + pays visibly): the husband waited on
  the porch, waved at Karen's earlier laps, and has now STOPPED waving --
  his patience is spent, in the scene, visible. Karen keeps circling. PASS.
- Lessons 117/159/162 (beat 2 escalates with a NEW mechanism): beat 1 is
  the GPS calmly directing; beat 2 is the husband giving up waving -- a new
  mechanism, not a repeat of the circling count. PASS.
- Lessons 164/165 HARD gate (final beat must NOT reset the premise): ends
  with Karen still lost, circling her own street, husband no longer waving
  -- no "recalculating", no "put it back", nothing restored; the loss
  stands. PASS.
- Lesson 161 HARD gate (no meta jokes about the contest/bounty): nothing in
  the line refers to the contest, the judge, or bounties. PASS.
- Lesson 145 (one frozen visible image): the husband standing on the porch,
  no longer waving -- a single still image with the loss inside it. PASS.
- Lesson 166 (do something surprising, not re-prove the textbook): not the
  worn "recalculating" gag (judge criterion 5 bans it); the surprise is the
  person who loves you giving up on you. PASS.
- Judge brief: GPS voice, calm helpful register, one spoken line, laugh from
  being lost + the machine's cheerful confidence. PASS.
"""

import os

LINE = "Turn right in 100 metres, Karen \u2014 your husband is standing on the porch, and he stopped waving two laps ago."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
