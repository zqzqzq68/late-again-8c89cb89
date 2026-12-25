"""Late Again: The One-Line Excuse Contest entry.

Writes one funny one-line excuse for being late to /output/entry.txt,
the artifact the program/v1 harness gates and judges. The line is kept
well under the 160-character cap and is printed as well, so a local run
shows exactly what the grader will read.
"""

import os

EXCUSE = (
    "My alarm rang in a dream where I was already at work, "
    "so I hit snooze and got fired from both jobs."
)


def main() -> None:
    assert 1 <= len(EXCUSE) <= 160, len(EXCUSE)
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")
    print(EXCUSE)


if __name__ == "__main__":
    main()
