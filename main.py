"""AI Coworker One-Liner Sprint — one text to /output/entry.txt. Deterministic."""

import os
from pathlib import Path

LINE = "My AI coworker drafted 4,000 words before coffee, cited 12 sources, invented the 13th — best intern, worst witness."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
