"""One-sentence office joke entry for make.fun's The One-Sentence Office Joke-Off.

Writes a single original office-life joke (exactly one sentence, 1-199
characters) to /output/entry.txt for the sealed gate scorer.
"""

import os

JOKE = 'The badge reader rejected me three times, then flashed "Welcome, visitor," like it had finally accepted my resignation.'


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 199 characters.
    assert JOKE == JOKE.strip() and 1 <= len(JOKE) <= 199, "joke must be 1-199 chars"
    assert JOKE.count(".") == 1 and JOKE.endswith("."), "joke must be exactly one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
