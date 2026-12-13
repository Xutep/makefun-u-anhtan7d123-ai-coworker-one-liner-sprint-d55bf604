"""Write one short line about working with an AI coworker."""

import os

LINE = (
    "My AI coworker is the perfect employee — instant, tireless, "
    "never late, and amnesiac by morning standup."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
