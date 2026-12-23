"""The funniest one-line excuse your alarm clock gave for not waking you.

Writes one line, in the alarm clock's own voice, to entry.txt in the
output directory (MAKEFUN_OUTPUT_DIR, default /output). Gate: UTF-8
text of 1 to 160 characters.
"""

import os
from pathlib import Path

# First person, guilty, and specific: it did its job, got slapped for
# it, and has now unionised its grievance into early retirement.
LINE = (
    "I rang twice, you slapped me like I owed you money, so I hit snooze "
    "on myself, filed for retirement, and let the sun do my job."
)


def main() -> None:
    assert 1 <= len(LINE) + 1 <= 160, len(LINE)
    assert "\n" not in LINE
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    for old in out_dir.iterdir():
        if old.is_file():
            old.unlink()
    target = out_dir / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
