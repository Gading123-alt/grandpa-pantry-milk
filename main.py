import os
from pathlib import Path

LINE = (
    "MARGARET, I'M LOCKED IN THE PANTRY. THE DOOR BETRAYED ME "
    "AFTER 40 YEARS. NO RUSH — I FOUND THE CHRISTMAS COOKIES. "
    "BRING MILK. —Harold"
)


def main():
    assert 1 <= len(LINE) <= 200
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
