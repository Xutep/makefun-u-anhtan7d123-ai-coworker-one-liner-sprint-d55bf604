"""Write one short line about working with an AI coworker."""

import os

LINE = (
    "My AI coworker is the perfect employee — instant, tireless, "
    "never late, and amnesiac by morning standup."
)


def main() -> None:
    line = " ".join(LINE.split())
    if not 1 <= len(line) <= 120:
        raise ValueError("entry line must be 1 to 120 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
