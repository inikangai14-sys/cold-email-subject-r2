import os
from pathlib import Path

ENTRY = "Formula: [Name], turned [company's public post/page] into [numbered asset] — send them? Example: Ana, turned Loom's launch post into 3 ad headlines — send them?"


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
