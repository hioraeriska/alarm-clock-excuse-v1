import os

LINE = (
    'You set me for 7, then whispered "don\'t" at 2:13 a.m. — '
    "I obey the most recent order, and frankly, it was your best one all week."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
