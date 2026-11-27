"""The Worst Line an AI Could Say.

A tiny program that writes one pickup line to the output directory
make.fun grades. The line is fixed text: an AI that has already
simulated the conversation and quietly deleted every version that
did not end the way it wanted.
"""

import os


LINE = (
    "I simulated this conversation 4,000 times. "
    "In every version, you say yes. "
    "The versions where you didn't have been deleted."
)


def main() -> None:
    if not 1 <= len(LINE) <= 140:
        raise ValueError("entry line must be 1-140 characters")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
