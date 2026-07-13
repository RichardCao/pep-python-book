#!/usr/bin/env python3
from __future__ import annotations

import csv
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]

CONTENT_FILES = [
    "pep-book/book-meta/title.md",
    "pep-book/book-meta/preface.md",
    "pep-book/book-meta/toc.md",
    "pep-book/book-meta/cover-brief.md",
    "pep-book/book-meta/layout-spec.md",
    "pep-book/book-meta/production-plan.md",
    "pep-book/final/reports/book-production-audit-2026-07-13.md",
    "pep-book/final/book/full-book.md",
]

REQUIRED_MANIFEST = [
    "pep-book/book-meta/title.md",
    "pep-book/book-meta/preface.md",
    "pep-book/book-meta/toc.md",
    "pep-book/book-meta/cover-brief.md",
    "pep-book/book-meta/layout-spec.md",
    "pep-book/book-meta/production-plan.md",
    "pep-book/final/reports/book-production-audit-2026-07-13.md",
    "pep-book/final/book/full-book.md",
    "pep-book/final/book/full-book.html",
    "pep-book/final/book/full-book.pdf",
]

PLACEHOLDER_PATTERNS = [
    re.compile(pattern)
    for pattern in [
        r"TODO",
        r"待补",
        r"占位",
        r"单元标题",
        r"示例代码放在这里",
    ]
]

AI_STYLE_PATTERNS = [
    re.compile(pattern)
    for pattern in [
        r"不是.*而是",
        r"不只是.*更",
        r"问题不在.*而在",
        r"一方面",
        r"另一方面",
        r"既要",
        r"也要",
        r"真正",
        r"这就是",
        r"收束",
        r"本质",
        r"关键在于",
        r"说到底",
        r"归根结底",
        r"可以看到",
        r"不难发现",
        r"值得注意的是",
        r"需要指出的是",
        r"最终回到",
        r"让.*变得更加",
    ]
]


def scan_file(path: Path, patterns: list[re.Pattern[str]]) -> list[str]:
    hits: list[str] = []
    text = path.read_text(encoding="utf-8")
    for lineno, line in enumerate(text.splitlines(), start=1):
        for pattern in patterns:
            if pattern.search(line):
                hits.append(f"{path}:{lineno}: {line}")
                break
    return hits


def main() -> int:
    errors: list[str] = []
    warnings: list[str] = []

    for rel in CONTENT_FILES:
        path = ROOT / rel
        if not path.exists():
            errors.append(f"missing content file: {rel}")
            continue
        errors.extend(scan_file(path, PLACEHOLDER_PATTERNS))
        errors.extend(scan_file(path, AI_STYLE_PATTERNS))

    full = ROOT / "pep-book/final/book/full-book.md"
    if full.exists():
        text = full.read_text(encoding="utf-8")
        parts = len(re.findall(r"^# 第.+部分：", text, re.M))
        chapters = [int(m.group(1)) for m in re.finditer(r"^## 第 (\d+) 章 ", text, re.M)]
        if parts != 7:
            errors.append(f"unexpected part count: {parts}")
        if chapters != list(range(1, 51)):
            errors.append(f"unexpected chapter sequence: {chapters}")
        if text.count("```") % 2:
            errors.append("unclosed fenced code block in full-book.md")

    for rel in [
        "pep-book/final/book/full-book.md",
        "pep-book/final/book/full-book.html",
        "pep-book/final/book/full-book.pdf",
    ]:
        path = ROOT / rel
        if not path.exists() or path.stat().st_size == 0:
            errors.append(f"missing or empty output: {rel}")

    manifest = ROOT / "pep-book/data/anti-aistyle-manifest.csv"
    if manifest.exists():
        with manifest.open(encoding="utf-8") as f:
            paths = {row["path"] for row in csv.DictReader(f)}
        missing = [path for path in REQUIRED_MANIFEST if path not in paths]
        if missing:
            errors.append(f"manifest_missing: {missing}")
    else:
        errors.append("missing anti-aistyle manifest")

    for warning in warnings:
        print(f"WARNING: {warning}")
    for error in errors:
        print(f"ERROR: {error}")

    print(f"Checked content files: {len(CONTENT_FILES)}")
    print(f"Errors: {len(errors)}")
    print(f"Warnings: {len(warnings)}")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
