"""Proof, Not Pitch: a reusable cold-email subject line formula."""

import os

LINE = (
    "Formula: [specific snag] in your [public asset] ([proof attached]) "
    "| Example: Double signup step in your checkout flow (annotated screenshot inside)"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
