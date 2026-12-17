#!/usr/bin/env python3
"""Write a reusable cold-email subject-line formula plus one filled example."""
import os
from pathlib import Path

TEXT = (
    "Formula: [Name], quick idea to [outcome] for [company] without [pain]?\n"
    "Example: Maya, quick idea to cut returns for LoopShoes without hiring more support staff?"
)


def validate(text: str) -> None:
    words = text.split()
    assert len(words) < 40, f"text is {len(words)} words, must be under 40"
    assert text.startswith("Formula:"), "must start with the formula"
    assert "\nExample:" in text, "must include one filled example"
    for placeholder in ("[Name]", "[outcome]", "[company]", "[pain]"):
        assert placeholder in text, f"missing placeholder {placeholder}"
    example = text.split("\nExample:", 1)[1]
    assert "[" not in example and "]" not in example, "example must be fully filled in"
    assert example.strip().endswith("?"), "example subject should invite a reply"
    assert len(example.split()) <= 14, "example subject should stay scannable"


def main() -> None:
    validate(TEXT)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")
    print(f"{len(TEXT.split())} words:")
    print(TEXT)


if __name__ == "__main__":
    main()
