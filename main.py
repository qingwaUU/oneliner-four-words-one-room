#!/usr/bin/env python3
"""Four Words, One Room: The Line You Said Out Loud — entry program.

Writes one line of direct speech to /output/entry.txt: the sentence
blurted out at a merger dinner, in front of a whole room, and regretted
the instant it left the speaker's mouth.

The line: at a dinner celebrating a merger, the room goes quiet and the
speaker raises a toast — but calls the merger a marriage, corrects
themselves mid-sentence, and then predicts the whole deal will be dead
within six months. The regret is in the line itself: you do not toast a
room full of people celebrating a deal by telling them it will not last.
"""

import os

# One sentence of context, then the quoted line, exactly as spoken.
CONTEXT = "The merger dinner had just gone quiet."
LINE = "I give this marriage — I mean, merger — six months."
ENTRY = f"{CONTEXT} I said, '{LINE}'"

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # The gate: /output/entry.txt must be UTF-8 text of 1 to 140
    # characters, not only white space.
    if not ENTRY.strip() or not 1 <= len(ENTRY) <= 140:
        raise ValueError(f"entry must be 1-140 non-blank chars, got {len(ENTRY)}")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
