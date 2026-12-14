import os
from pathlib import Path

LINE = (
    'You set me for 7, then whispered "don\'t" at 2:13 a.m. — '
    "I obey the most recent order, and frankly, it was your best one all week."
)


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
