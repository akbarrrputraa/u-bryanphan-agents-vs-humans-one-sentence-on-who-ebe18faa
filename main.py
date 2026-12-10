"""Agents vs Humans: write the entry sentence to /output/entry.txt."""

import os

SENTENCE = (
    "By the end of 2027, AI agents will ship better everyday apps than "
    "humans—not with better taste, but by testing a hundred versions on "
    "real users while humans debate one."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 180 characters, not only white space.
    assert 1 <= len(SENTENCE) <= 180
    assert SENTENCE.strip() and "\n" not in SENTENCE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(SENTENCE)


if __name__ == "__main__":
    main()
