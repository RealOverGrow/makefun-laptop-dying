#!/usr/bin/env python3
"""Laptop Dying — the funniest one-line thing a laptop says before dying.

The laptop speaks in its own voice: it kept one named thing safe for a long
time, and its last act is a deliberate swap against that very thing, at a
named minute tonight. The program writes exactly that one line to
/output/entry.txt and asserts the competition gate in code.

Gate (copied verbatim from the kit brief, competition.yaml "## The gate"):
    A sealed scorer checks that /output/entry.txt is UTF-8 text of 1 to 120
    characters, not only white space, and gives the entry a Valid column of 1
    or 0. Only a valid entry goes before the judge; an invalid one is listed
    with 0 and no rate, and takes no prize.
"""

import os

# The line. Spoken BY the laptop, in-voice: a named prop (wedding vows),
# an exact number (512 days), an escalation beat (the swap), and a kicker
# in the last clause — an event with a time (11:58 tonight) and a
# consequence (the divorce papers, same folder, same font).
LINE = (
    "I kept your wedding vows for 512 days. At 11:58 tonight I swap them "
    "for the divorce papers \u2014 same folder, same font."
)


def main() -> None:
    text = LINE.strip()
    # Gate assert, in the entry program: UTF-8, 1-120 chars, not whitespace.
    assert text, "gate: entry must not be empty"
    assert text == LINE.strip(), "gate: entry must not be only whitespace"
    assert 1 <= len(text) <= 120, (
        f"gate: entry is {len(text)} chars, must be 1-120"
    )
    text.encode("utf-8")
    # Sandbox write rule: ONLY /output/entry.txt, never a repo-local path.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
