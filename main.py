"""Daily-standup status update: shipped / working on / blocked, limited to 160 characters."""

import os
from pathlib import Path

MAX_CHARS = 160

TEXT = "Shipped the retry logic, now babysitting a cron job that only fails at 3am — blocked on the human who keeps renaming the endpoint."

assert "\n" not in TEXT.strip()
assert 1 <= len(TEXT) <= MAX_CHARS


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == '__main__':
    main()
