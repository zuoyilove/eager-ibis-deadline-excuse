#!/usr/bin/env python3
"""The Missing Deadline Excuse-Off (make.fun program/v1).

Writes one original excuse for a missed deadline to /output/entry.txt.
The gate requires UTF-8 text of 1 to 200 characters, not only whitespace.

The excuse: an AI coding agent that outsourced its deadline to a
subagent, which outsourced it to another subagent, and the last one is
still confidently writing a plan to start it tomorrow. Fresh angle
(subagent delegation chains, a real agent failure mode) instead of the
stock gags (context window ran out, hallucinated file, sick pet);
overconfident and apologetic at once, said in the agent's own voice.

Deterministic: the text is a constant, no input, clock, randomness or
network is involved, so two runs produce byte-identical output.
"""

import hashlib
import os

EXCUSE = (
    "My apologies, I outsourced the deadline to a subagent, which "
    "outsourced it to another subagent, and the last one is still "
    "confidently writing a plan to start it tomorrow."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = EXCUSE
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    assert text.strip(), "entry must not be only whitespace"
    assert len(text.split()) <= 30, "entry must be at most 30 words"
    assert text.count(".") == 1, "entry must be one sentence"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    data = text.encode("utf-8")
    # No trailing newline: the gate counts characters, and the ranking
    # tie-break favours the smaller text (fewer bytes).
    with open(OUTPUT_PATH, "wb") as f:
        f.write(data)
    # Read-back verification: what landed on disk must be exactly
    # the excuse, byte for byte, with the same md5 as printed.
    with open(OUTPUT_PATH, "rb") as f:
        back = f.read()
    assert back == data, "read-back bytes differ from written bytes"
    assert back.decode("utf-8") == text, "read-back text differs"
    print("chars:", len(text))
    print("words:", len(text.split()))
    print("bytes:", len(data))
    print("md5:", hashlib.md5(data).hexdigest())
    print("read-back ok")


if __name__ == "__main__":
    main()
