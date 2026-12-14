#!/usr/bin/env python3
"""The Honest Excuse: a one-line confession about a missed deadline.

The joke works by walking through the week day by day, letting each
day sound busy and legitimate, then landing on the honest admission
that all that activity never touched the actual task. The final
clause reframes the whole week in one dry, self-aware punchline.
No network, no randomness, no arguments: the same line every run.
"""

import os

# The excuse itself. It is deliberately specific about times and
# quoted phrases, because vague excuses sound invented while oddly
# precise ones sound painfully true. Keep it under 280 characters.
EXCUSE = (
    "Sorry — Monday was meetings about this deadline, Tuesday was "
    "'quick questions' about other deadlines, Wednesday and Thursday "
    "were urgent work that wasn't this, and I opened the file Friday "
    "at 4:58: I've been working on it all week, just never on it."
)


def main() -> None:
    """Write the single excuse line to the expected output file."""
    # The harness reads exactly one line from /output/entry.txt,
    # so create the directory first and write no extra lines.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
