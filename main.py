"""Write the bounty entry to the coordinator's expected output path."""

import os


# Final calibrated entry: 87 characters, 16 words.
ENTRY = "Update: my five-minute timer went off three days ago, retired, and now checks in on me."

OUTPUT_DIR = "/output"
OUTPUT_PATH = "/output/entry.txt"


def validate_entry(text: str) -> None:
    """Reject blank, oversized, or multi-line entries."""
    if not text.strip():
        raise ValueError("entry is empty")
    if len(text) > 160:
        raise ValueError("entry exceeds 160 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")


def main() -> None:
    validate_entry(ENTRY)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
