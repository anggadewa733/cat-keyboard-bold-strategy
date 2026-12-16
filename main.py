"""One-liner joke: the cat, the keyboard, and the approved budget.

The joke is built as a concrete scene with a second twist. A cat sitting on
a keyboard and emailing gibberish to the boss is already a small disaster;
the boss replying "bold strategy" is the first turn, and him approving the
budget on the strength of it is the escalation that makes the line land.
Everything is named and specific (cat, keyboard, the exact gibberish, the
boss, the budget) so the reader sees the whole scene in one breath, and it
stays light and family-friendly with no brands or links.
"""

import os
from pathlib import Path

LINE = (
    "My cat sat on my keyboard and emailed 'asdfgh' to my boss; "
    "he replied 'bold strategy' and approved the budget."
)


def main() -> None:
    # Gate check first: fail loudly rather than emit an out-of-spec entry.
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars, gate is 1-200"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
