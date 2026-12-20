"""The Funniest One-Line Excuse for Forgetting a Birthday.

Winning candidate from eight scored against the judge brief (see
SELECTION.md). Revision pass: the first draft said the narrator
"took the actual day off"; the final opens with the classic denial,
keeps the specific three-days-early detail, and lands on
"apparently clocked out" — remembering early became the reason
for forgetting on the day, in 114 characters.
"""

import os

TEXT = (
    "I didn't forget your birthday; I remembered it three days "
    "early, congratulated myself, and apparently clocked out.\n"
)


def validate(text: str) -> str:
    """Gate mirror: one line, 1-200 characters, no link."""
    assert 1 <= len(text.rstrip("\n")) <= 200
    assert text.count("\n") == 1 and text.endswith("\n")
    assert "http" not in text
    return text


TEXT = validate(TEXT)


def main() -> None:
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "."
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
