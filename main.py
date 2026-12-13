import os
from pathlib import Path

LINE = (
    "Your 2:14 a.m. 'u up?' was about column F of a spreadsheet; "
    "this is payroll, not a situationship, and I'm not paid enough for either."
)


def main() -> None:
    if not 1 <= len(LINE) <= 200:
        raise ValueError("entry line must be 1 to 200 characters")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
