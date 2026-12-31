#!/usr/bin/env python3
from __future__ import annotations

import csv
import html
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
    "pep-book/final/book/full-book.md",
]

REQUIRED_MANIFEST = [
    "pep-book/book-meta/title.md",
    "pep-book/book-meta/preface.md",
    "pep-book/book-meta/toc.md",
    "pep-book/book-meta/cover-brief.md",
    "pep-book/book-meta/layout-spec.md",
    "pep-book/book-meta/production-plan.md",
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


def destination(link: dict) -> int | None:
    page = link.get("page")
    if isinstance(page, int) and page >= 0:
        return page + 1
    if isinstance(page, str) and page.isdigit() and link.get("view") == "Fit":
        return int(page)
    return None


def main() -> int:
    errors: list[str] = []
    warnings: list[str] = []

    for rel in CONTENT_FILES:
        path = ROOT / rel
        if not path.exists():
            errors.append(f"missing content file: {rel}")
            continue
        errors.extend(scan_file(path, PLACEHOLDER_PATTERNS))
        warnings.extend(scan_file(path, AI_STYLE_PATTERNS))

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

    title = (ROOT / "pep-book/book-meta/title.md").read_text(encoding="utf-8")
    edition = " / ".join(line.split("：", 1)[1] for line in title.splitlines()
                         if line.startswith(("版本：", "生成日期：")))
    print(f"Edition: {edition}")
    html_path = full.with_suffix(".html")
    if html_path.is_file() and full.is_file():
        page = html_path.read_text(encoding="utf-8")
        if re.search(r"<code>[^<]*<a\b", page):
            errors.append("unexpected link in inline code")
        for signature in re.findall(r"`(def [^`\n]+)`", full.read_text(encoding="utf-8")):
            if f"<code>{html.escape(signature)}</code>" not in page:
                errors.append(f"damaged inline signature: {signature}")
        for number in range(1, 51):
            for prefix in ("chapter", "exercise"):
                anchor = f"{prefix}-{number}"
                if page.count(f'id="{anchor}"') != 1 or f'href="#{anchor}"' not in page:
                    errors.append(f"missing HTML destination: {anchor}")
        if page.count('href="#contents"') != 50 or page.count('id="contents"') != 1:
            errors.append("missing contents navigation")
        if "X | Y" not in html.unescape(page) or "# /// script" not in page:
            errors.append("damaged union table or PEP 723 block")

    pdf_path = ROOT / "pep-book/final/book/full-book.pdf"
    if pdf_path.exists():
        import pymupdf

        with pymupdf.open(pdf_path) as document:
            outline = document.get_toc()
            expected = [f"第 {number} 章 " for number in range(1, 51)]
            actual = [title for level, title, page in outline if level == 2]
            if len(actual) != 50 or any(not title.startswith(prefix) for title, prefix in zip(actual, expected)):
                errors.append("PDF chapter bookmarks missing or out of order")
            if not edition or edition not in document.metadata["title"]:
                errors.append("wrong PDF edition")
            if len(outline) != 59:
                errors.append("expected 59 PDF bookmarks")
            else:
                toc_start = outline[1][2]
                body_start = outline[2][2]
                targets = [destination(link) for page in document.pages(toc_start - 1, body_start - 1)
                           for link in page.get_links() if destination(link) is not None]
                if targets != [entry[2] for entry in outline[2:]]:
                    errors.append("PDF contents and bookmark targets differ")
                if not all(any(destination(link) == toc_start for link in page.get_links())
                           for page in document.pages(body_start - 1, len(document))):
                    errors.append("missing PDF contents return link")
            if not any(link.get("uri") for page in document.pages(2, len(document)) for link in page.get_links()):
                errors.append("missing external links in PDF")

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
