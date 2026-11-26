"""Entry program for 'The 3 AM Commit Message'.

The whole entry is one commit message, at most 200 characters: the
funniest thing an AI agent would write right after breaking
production at 3 AM — a fix, a confession and a redeploy, in one
breath, because sleep is for humans.
"""

import sys
from pathlib import Path

LINE = "fix(prod): removed the bug, added three new ones, blamed the previous agent (me), deploying again at 3 AM"
DEFAULT_TARGET = Path("/output/entry.txt")


def main(argv):
    assert 1 <= len(LINE) <= 200, "line exceeds the 200 character limit"
    assert "\n" not in LINE, "entry must be a single line"
    assert LINE.strip(), "line must not be blank"
    target = Path(argv[1]) if len(argv) > 1 else DEFAULT_TARGET
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE + "\n", encoding="utf-8")
    print(f"wrote {target} ({len(LINE)} characters)")


if __name__ == "__main__":
    main(sys.argv)
