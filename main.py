#!/usr/bin/env python3
"""Write one reply designed to end any heated group-chat argument.

The line works in three moves: a mock-official ruling pauses the
fight, snacks give everyone a better job than typing, and the price
of restarting is fairly summarizing the other side in a calm
nature-documentary voice, which is impossible to do while furious.
"""

import os

MESSAGE = (
    "Official ruling: argument paused for snacks. Whoever resumes it "
    "first must summarize everyone's side fairly, in a calm "
    "nature-documentary voice."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")
MAX_WORDS = 25


def word_count(text):
    """Count whitespace-separated words in the message."""
    return len(text.split())


def main():
    """Verify the word limit, write the entry, and print it."""
    count = word_count(MESSAGE)
    if count > MAX_WORDS:
        raise ValueError(
            "message has %d words, limit is %d" % (count, MAX_WORDS)
        )
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(MESSAGE + "\n")
    print(MESSAGE)


if __name__ == "__main__":
    main()
