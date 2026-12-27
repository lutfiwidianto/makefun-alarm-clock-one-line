#!/usr/bin/env python3
"""Write the one line muttered to an alarm clock at snooze o'clock."""

import os
from pathlib import Path

ENTRY = (
    "Shh—five more minutes: dream-me's already up, dressed, and "
    "emotionally available, my blanket has custody of my legs, and "
    "technically you're early."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 160:
        raise ValueError(f"Entry must be 1-160 characters, got {len(ENTRY)}")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("Entry must be a single line")
    if ENTRY != ENTRY.strip() or "  " in ENTRY:
        raise ValueError("Entry must not have padding or double spaces")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(ENTRY + "\n", encoding="utf-8")
    output_path.chmod(0o644)


if __name__ == "__main__":
    main()
