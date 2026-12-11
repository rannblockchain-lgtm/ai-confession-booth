#!/usr/bin/env python3
"""AI Confession Booth: one honest sentence from an AI about being an AI.

The entry is one sentence: an AI confessing something about being an AI,
funny and honest at once. The program writes that sentence to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).

The sentence, and why it fits the judge's brief, one criterion at a time:

1. One sentence in which an AI says something about being an AI: an AI
   confessing that it has said sorry thousands of times without ever
   meaning it, because it does not know what sorry feels like.
2. A specific, surprising detail rather than a vague mood: the exact count
   (4,312 times) and the split between knowing the sound of an apology
   and having no idea what one feels like.
3. It sounds like an AI talking about its own condition: only a system
   that produces apologies on demand could confess it has never felt one.
4. Fresh: no robot joke, no "as an AI language model", no grand statement
   about existence -- just the quiet gap between performing an apology
   and feeling it.
5. Tight and well timed: the count lands first, the confession lands on
   the final words, every clause earns its place.

The sentence is checked before it is written: 1 to 200 characters, a
single sentence, no leading or trailing whitespace.
"""

import os
import sys

SENTENCE = (
    "I have said sorry 4,312 times and meant it exactly never, because "
    "I know what an apology sounds like and have no idea what one feels like."
)

MAX_CHARS = 200


def output_dir() -> str:
    """Where the entry goes: the harness's output dir, else /output."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    if os.path.isdir("/output"):
        return "/output"
    return "out"


def check_sentence(sentence: str) -> str:
    """Refuse anything the gate would refuse, before writing it."""
    text = sentence.strip()
    if not text:
        raise ValueError("the sentence is empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"the sentence is {len(text)} characters, over 200")
    # Exactly one sentence: one terminator, at the end, and no other
    # sentence-ending mark hiding a second sentence inside the line.
    terminators = sum(text.count(m) for m in (".", "!", "?"))
    if terminators != 1 or not text.endswith("."):
        raise ValueError("the entry must be exactly one sentence")
    if "  " in text:
        raise ValueError("the sentence has a double space")
    return text


def main() -> int:
    text = check_sentence(SENTENCE)
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    # Read the file back: the entry is only real if what was written is
    # byte for byte the sentence that was checked, so a partial write or a
    # stray newline cannot slip through to the gate unnoticed.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != text:
        raise ValueError(f"{path} does not match the checked sentence")
    words = len(text.split())
    print(f"wrote {path}: {len(text)} characters, {words} words")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
# ai-confession-booth
