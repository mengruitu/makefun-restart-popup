import os
from pathlib import Path


ENTRY = (
    "I need a minute to restart, so I’ll erase your unsaved paragraph, reopen all "
    "32 tabs, and leave you the afternoon to figure out where you left off."
)


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
