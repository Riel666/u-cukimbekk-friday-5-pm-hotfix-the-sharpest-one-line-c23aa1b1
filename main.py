"""Write one git commit line for a Friday 5 PM production hotfix (max 100 characters), to /output/entry.txt.

Sharp and plausible: what broke and that it is fixed, wit from the hour itself, no exclamation marks."""

import os

LINE = "hotfix: revert the Friday deploy that broke checkout, back up before 6 PM"

MAX_CHARS = 100


def main():
    assert 1 <= len(LINE) <= MAX_CHARS, len(LINE)
    assert LINE == LINE.strip()
    assert "\n" not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
