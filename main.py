"""Funniest Loading Screen Tip for Real Life Wins — make.fun entry.

Writes one loading screen tip (one sentence, at most 25 words) to
/output/entry.txt. Deterministic, no network, no input.
"""

import os

ENTRY = (
    "Remember: your phone storage is full of 4,000 screenshots, "
    "including this tip, the recipe, and seventeen photos of a "
    "parking meter from March."
)


def check_entry(text: str) -> None:
    """Enforce the bounty gate: one sentence, at most 25 words."""
    words = text.split()
    assert 1 <= len(words) <= 25, f"gate is 1-25 words, got {len(words)}"
    assert "\n" not in text, "entry must be a single line"
    assert text.endswith("."), "entry must be one complete sentence"
    assert text.count(". ") == 0, "entry must be a single sentence"


def main() -> None:
    check_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    out = "/output/entry.txt"
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    os.chmod(out, 0o644)
    # Read back and confirm the grader-visible file matches the entry.
    with open(out, encoding="utf-8") as fh:
        written = fh.read().strip()
    assert written == ENTRY, "output file does not match ENTRY"
    check_entry(written)


if __name__ == "__main__":
    main()
