"""One-sentence office joke entry for make.fun's The One-Sentence Office Joke-Off."""

import os

JOKE = 'The badge reader rejected me three times, then flashed "Welcome, visitor," like it had finally accepted my resignation.'


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
