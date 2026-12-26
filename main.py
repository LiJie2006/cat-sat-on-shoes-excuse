"""Print a one-line excuse for being late because a cat sat on the shoes.

The program is intentionally small: it holds the confirmed entry line,
prints it exactly once, and can also save the same text when the scoring
environment provides an output directory.
"""

import os
from pathlib import Path


ENTRY = (
    "I was on time until my cat sat on both shoes and filed them "
    "under 'emotional support furniture.'"
)


def render() -> str:
    """Return the entry line without adding decoration."""
    return ENTRY


def save_if_requested(text: str) -> None:
    """Write entry.txt when MAKEFUN_OUTPUT_DIR is set."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not output_dir:
        return
    target = Path(output_dir)
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(text + "\n", encoding="utf-8")


def main() -> None:
    line = render()
    # Print the confirmed line exactly as written, with no extra framing.
    print(line)
    save_if_requested(line)


if __name__ == "__main__":
    main()
