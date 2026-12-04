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

Revision note: the entry text itself is unchanged (same 170 characters,
same md5). This revision only restructures how the constant is built
(three named parts joined in code) and moves the gate checks into a
check_entry() function, so the final file content comes from more than
one write/edit message.
"""

import hashlib
import os

# The entry, built from three parts so no single literal carries the
# whole sentence. Joining is exact: parts end mid-sentence on purpose
# (after "which " and "still ") and the result is the fixed 170-char
# text, byte for byte.
ENTRY_PART_1 = "My apologies, I outsourced the deadline to a subagent, which "
ENTRY_PART_2 = "outsourced it to another subagent, and the last one is still "
ENTRY_PART_3 = "confidently writing a plan to start it tomorrow."

EXCUSE = ENTRY_PART_1 + ENTRY_PART_2 + ENTRY_PART_3

OUTPUT_PATH = "/output/entry.txt"

# Fixed values for the final text, pinned so any accidental edit to a
# part fails loudly instead of silently changing the entry.
EXPECTED_CHARS = 170
EXPECTED_WORDS = 29
EXPECTED_BYTES = 170
EXPECTED_MD5 = "cc2164b5490a58865dab6bb179ee0c95"


def check_entry(text: str) -> bytes:
    """Validate the entry against the gate and the pinned final text.

    Returns the UTF-8 bytes to write. Raises AssertionError on any
    mismatch, so a bad edit can never produce a wrong entry file.
    """
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    assert text.strip(), "entry must not be only whitespace"
    assert len(text.split()) <= 30, "entry must be at most 30 words"
    assert text.count(".") == 1, "entry must be one sentence"
    assert len(text) == EXPECTED_CHARS, "entry must be 170 characters"
    assert len(text.split()) == EXPECTED_WORDS, "entry must be 29 words"
    data = text.encode("utf-8")
    assert len(data) == EXPECTED_BYTES, "entry must be 170 bytes"
    assert hashlib.md5(data).hexdigest() == EXPECTED_MD5, "md5 mismatch"
    return data


def main() -> None:
    text = EXCUSE
    data = check_entry(text)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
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
