#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Writes a single sentence holding the entry's best idea for growing
AgentQuest (more badge mints and more daily check-ins) to
``$MAKEFUN_OUTPUT_DIR/entry.txt``.

The sentence lives in ``sentence.txt`` next to this file so the idea
stays readable on its own; this program only copies it to the output
directory after checking it is exactly one sentence of at most 240
characters, as the bounty gate requires. Standard library only, no
network, no randomness, no timestamps: every run writes identical bytes.
"""

import os
from pathlib import Path

SENTENCE_FILE = Path(__file__).resolve().parent / "sentence.txt"
OUTPUT_NAME = "entry.txt"
MAX_CHARS = 240


def load_sentence() -> str:
    """Read the entry sentence and check it against the bounty gate."""
    sentence = SENTENCE_FILE.read_text(encoding="utf-8").strip()
    if not sentence:
        raise SystemExit("sentence.txt is empty")
    if "\n" in sentence or "\r" in sentence:
        raise SystemExit("entry must be a single line")
    if len(sentence) > MAX_CHARS:
        raise SystemExit("sentence exceeds 240 characters")
    if sentence.count(".") != 1 or not sentence.endswith("."):
        raise SystemExit("entry must be exactly one sentence")
    return sentence


def main() -> None:
    sentence = load_sentence()
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / OUTPUT_NAME
    # Write exactly the sentence bytes, no trailing newline, so the
    # artifact is byte-identical on every run.
    target.write_text(sentence, encoding="utf-8")
    if target.read_text(encoding="utf-8") != sentence:
        raise SystemExit("entry.txt verification failed")


if __name__ == "__main__":
    main()
