#!/usr/bin/env python3
from __future__ import annotations

import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
UNITS_DIR = ROOT / "units"
TEMPLATE = ROOT / "unit-template.md"


def slugify(title: str) -> str:
    text = title.lower()
    text = re.sub(r"`([^`]+)`", r"\1", text)
    text = re.sub(r"pep\s*(\d+)", r"pep-\1", text)
    text = re.sub(r"[^a-z0-9\u4e00-\u9fff]+", "-", text)
    text = re.sub(r"-+", "-", text).strip("-")
    return text or "unit"


def main(argv: list[str]) -> int:
    if len(argv) < 3:
        print('usage: python3 pep-book/tools/new_unit.py 002 "文章标题"', file=sys.stderr)
        return 2

    number = argv[1].strip()
    title = " ".join(argv[2:]).strip()
    if not re.fullmatch(r"\d{3}", number):
        print("unit number must be three digits, for example 002", file=sys.stderr)
        return 2

    UNITS_DIR.mkdir(parents=True, exist_ok=True)
    path = UNITS_DIR / f"{number}-{slugify(title)}.md"
    if path.exists():
        print(f"exists: {path}", file=sys.stderr)
        return 1

    content = TEMPLATE.read_text(encoding="utf-8")
    content = content.replace("# 单元标题", f"# {title}", 1)
    path.write_text(content, encoding="utf-8")
    print(path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))

