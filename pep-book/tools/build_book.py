#!/usr/bin/env python3
from __future__ import annotations

import argparse
import html
import io
import re
import subprocess
import tempfile
from dataclasses import dataclass
from pathlib import Path

from pypdf import PdfReader, PdfWriter
from pypdf.generic import ArrayObject, DictionaryObject, FloatObject, NameObject, NumberObject
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.cidfonts import UnicodeCIDFont
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas


ROOT = Path(__file__).resolve().parents[2]
BOOK_ROOT = ROOT / "pep-book"
META_DIR = BOOK_ROOT / "book-meta"
FINAL_BOOK_DIR = BOOK_ROOT / "final" / "book"

TITLE_FILE = META_DIR / "title.md"
PREFACE_FILE = META_DIR / "preface.md"
TOC_FILE = META_DIR / "toc.md"
COVER_IMAGE = META_DIR / "peppython.png"

FULL_MD = FINAL_BOOK_DIR / "full-book.md"
FULL_HTML = FINAL_BOOK_DIR / "full-book.html"
FULL_PDF = FINAL_BOOK_DIR / "full-book.pdf"

AUTHOR_NAME = "加菲假肥"
AUTHOR_EMAIL = "create0818@163.com"
PROJECT_URL = "https://github.com/RichardCao/pep-python-book"
BOOK_TITLE = "读懂 Python"
BOOK_SUBTITLE = "从 PEP 看语言设计"
BOOK_FULL_TITLE = f"{BOOK_TITLE}：{BOOK_SUBTITLE}"
EDITION = " / ".join(
    line.split("：", 1)[1] for line in TITLE_FILE.read_text(encoding="utf-8").splitlines()
    if line.startswith(("版本：", "生成日期："))
)

PAGE_WIDTH, PAGE_HEIGHT = A4
FONT_REGULAR = "BookSans"
FONT_BOLD = "BookSansBold"
FONT_MONO = "BookMono"


@dataclass(frozen=True)
class Chapter:
    number: int
    title: str
    path: Path


@dataclass(frozen=True)
class Part:
    title: str
    intro: str
    chapters: list[Chapter]


@dataclass(frozen=True)
class PdfSegment:
    title: str
    path: Path
    pages: int
    toc_title: str
    toc_level: int
    start_page: int = 0


@dataclass(frozen=True)
class TocLink:
    toc_page: int
    rect: tuple[float, float, float, float]
    target_page: int


PART_RE = re.compile(r"^##\s+(第.+部分：.+)$")
CHAPTER_RE = re.compile(r"^- 第\s+(\d+)\s+章\s+(.+?)：`(.+?)`$")


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8").replace("\r\n", "\n")


def parse_toc() -> list[Part]:
    lines = read_text(TOC_FILE).splitlines()
    parts: list[Part] = []
    current_title: str | None = None
    intro_lines: list[str] = []
    chapters: list[Chapter] = []

    def flush() -> None:
        nonlocal current_title, intro_lines, chapters
        if current_title is None:
            return
        intro = "\n".join(line for line in intro_lines).strip()
        parts.append(Part(current_title, intro, chapters))
        current_title = None
        intro_lines = []
        chapters = []

    for line in lines:
        part_match = PART_RE.match(line)
        if part_match:
            flush()
            current_title = part_match.group(1)
            continue

        chapter_match = CHAPTER_RE.match(line)
        if chapter_match:
            if current_title is None:
                raise ValueError(f"chapter outside part: {line}")
            number = int(chapter_match.group(1))
            title = chapter_match.group(2).strip()
            rel_path = Path(chapter_match.group(3))
            path = ROOT / rel_path
            if not path.exists():
                raise FileNotFoundError(path)
            chapters.append(Chapter(number, title, path))
            continue

        if current_title is not None and line.strip():
            intro_lines.append(line)

    flush()
    return parts


def transform_chapter(chapter: Chapter) -> str:
    source = read_text(chapter.path).strip()
    lines = source.splitlines()
    out: list[str] = []
    replaced_title = False

    for line in lines:
        if line.startswith("# ") and not replaced_title:
            out.append(f"## 第 {chapter.number} 章 {chapter.title}")
            replaced_title = True
            continue
        if line.startswith("## "):
            out.append("#" + line)
            continue
        if line.startswith("### "):
            out.append("#" + line)
            continue
        out.append(line)

    if not replaced_title:
        raise ValueError(f"missing top-level title in {chapter.path}")
    return "\n".join(out).strip() + "\n"


def build_markdown() -> str:
    parts = parse_toc()
    chapter_numbers = [chapter.number for part in parts for chapter in part.chapters]
    if chapter_numbers != list(range(1, 51)):
        raise ValueError(f"unexpected chapter sequence: {chapter_numbers}")

    title = read_text(TITLE_FILE).strip()
    preface = read_text(PREFACE_FILE).strip()
    contents = ['<a id="contents"></a>', "# 目录"]
    for part in parts:
        contents.append(f"### {part.title}")
        for chapter in part.chapters:
            contents.append(f"- [第 {chapter.number} 章 {chapter.title}](#chapter-{chapter.number}) · [练习](#exercise-{chapter.number})")
    toc = "\n\n".join(contents)

    chunks: list[str] = [title, preface, toc]
    for part in parts:
        chunks.append(f"# {part.title}\n\n{part.intro}".strip())
        for chapter in part.chapters:
            body = transform_chapter(chapter).replace(
                "### 练习：", f'<a id="exercise-{chapter.number}"></a>\n\n### 练习：', 1
            )
            chunks.append(f'<a id="chapter-{chapter.number}"></a>\n\n{body}\n[返回目录](#contents)')
    return "\n\n".join(chunk.strip() for chunk in chunks if chunk.strip()) + "\n"


def inline_markdown(text: str) -> str:
    spans = []

    def protect(match: re.Match[str]) -> str:
        spans.append(f"<code>{match[1]}</code>")
        return f"\x00{len(spans) - 1}\x00"

    escaped = re.sub(r"`([^`\n]+)`", protect, html.escape(text).replace("\x00", "\ufffd"))
    escaped = re.sub(r"(?<!\()(https?://[a-zA-Z0-9./_#@-]+)(?=$|\s)", r'<a href="\1">\1</a>', escaped)
    escaped = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", escaped)
    escaped = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', escaped)
    return re.sub(r"\x00(\d+)\x00", lambda match: spans[int(match[1])], escaped)


def split_table_row(line: str) -> list[str]:
    stripped = line.strip()
    if stripped.startswith("|"):
        stripped = stripped[1:]
    if stripped.endswith("|"):
        stripped = stripped[:-1]
    return [cell.strip().replace(r"\|", "|") for cell in re.split(r"(?<!\\)\|", stripped)]


def is_table_separator(line: str) -> bool:
    cells = split_table_row(line)
    if not cells:
        return False
    return all(re.fullmatch(r":?-{3,}:?", cell.strip()) for cell in cells)


def markdown_to_html(markdown: str) -> str:
    lines = markdown.splitlines()
    body: list[str] = []
    in_code = False
    code_lang = ""
    code_lines: list[str] = []
    in_list = False
    paragraph: list[str] = []

    def flush_paragraph() -> None:
        nonlocal paragraph
        if paragraph:
            body.append(f"<p>{inline_markdown(' '.join(paragraph))}</p>")
            paragraph = []

    def close_list() -> None:
        nonlocal in_list
        if in_list:
            body.append("</ul>")
            in_list = False

    i = 0
    while i < len(lines):
        line = lines[i]
        if line.startswith("```"):
            if in_code:
                lang_class = f' class="language-{html.escape(code_lang)}"' if code_lang else ""
                body.append(f"<pre><code{lang_class}>{html.escape(chr(10).join(code_lines))}</code></pre>")
                code_lines = []
                code_lang = ""
                in_code = False
            else:
                flush_paragraph()
                close_list()
                code_lang = line[3:].strip()
                in_code = True
            i += 1
            continue

        if in_code:
            code_lines.append(line)
            i += 1
            continue

        if not line.strip():
            flush_paragraph()
            close_list()
            i += 1
            continue

        if (
            line.strip().startswith("|")
            and i + 1 < len(lines)
            and is_table_separator(lines[i + 1])
        ):
            flush_paragraph()
            close_list()
            headers = split_table_row(line)
            body.append('<div class="table-wrap"><table>')
            body.append("<thead><tr>")
            for cell in headers:
                body.append(f"<th>{inline_markdown(cell)}</th>")
            body.append("</tr></thead>")
            body.append("<tbody>")
            i += 2
            while i < len(lines) and lines[i].strip().startswith("|"):
                cells = split_table_row(lines[i])
                body.append("<tr>")
                for index in range(len(headers)):
                    cell = cells[index] if index < len(cells) else ""
                    body.append(f"<td>{inline_markdown(cell)}</td>")
                body.append("</tr>")
                i += 1
            body.append("</tbody></table></div>")
            continue

        if re.fullmatch(r'<a id="(?:contents|(?:chapter|exercise)-\d+)"></a>', line):
            flush_paragraph()
            close_list()
            body.append(line)
            i += 1
            continue

        heading = re.match(r"^(#{1,6})\s+(.+)$", line)
        if heading:
            flush_paragraph()
            close_list()
            level = len(heading.group(1))
            text = inline_markdown(heading.group(2).strip())
            chapter_class = ' class="chapter-title"' if level == 2 and "第 " in heading.group(2) else ""
            part_class = ' class="part-title"' if level == 1 and "部分：" in heading.group(2) else ""
            body.append(f"<h{level}{chapter_class}{part_class}>{text}</h{level}>")
            i += 1
            continue

        list_item = re.match(r"^(?:-|\d+\.)\s+(.+)$", line)
        if list_item:
            flush_paragraph()
            if not in_list:
                body.append("<ul>")
                in_list = True
            body.append(f"<li>{inline_markdown(list_item.group(1).strip())}</li>")
            i += 1
            continue

        paragraph.append(line.strip())
        i += 1

    flush_paragraph()
    close_list()
    if in_code:
        raise ValueError("unclosed code fence")

    title = "读懂 Python：从 PEP 看语言设计"
    css = """
body {
  margin: 0;
  color: #1f2328;
  background: #f6f5f0;
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", "Noto Sans CJK SC", "Microsoft YaHei", sans-serif;
}
main {
  max-width: 860px;
  margin: 0 auto;
  padding: 56px 28px 96px;
  background: #ffffff;
}
h1, h2, h3, h4 {
  line-height: 1.35;
  color: #111827;
}
h1 {
  margin: 2.4em 0 0.8em;
  font-size: 2rem;
}
h1:first-child {
  margin-top: 0;
  font-size: 2.6rem;
}
h2 {
  margin: 2.2em 0 0.8em;
  font-size: 1.55rem;
}
h3 {
  margin: 1.8em 0 0.7em;
  font-size: 1.2rem;
}
p, li {
  font-size: 16px;
  line-height: 1.72;
}
li {
  margin: 0.25em 0;
}
a {
  color: #145677;
  overflow-wrap: anywhere;
}
code {
  font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
  font-size: 0.92em;
  background: #f1f3f5;
  padding: 0.08em 0.28em;
  border-radius: 4px;
}
pre {
  overflow-x: auto;
  padding: 16px;
  border-radius: 8px;
  background: #f1f3f5;
  border: 1px solid #e5e7eb;
}
pre code {
  padding: 0;
  background: transparent;
  border-radius: 0;
  font-size: 13px;
  line-height: 1.58;
}
.table-wrap {
  width: 100%;
  overflow-x: auto;
  margin: 1.1em 0 1.4em;
}
table {
  width: 100%;
  border-collapse: collapse;
  table-layout: fixed;
  font-size: 13px;
}
th,
td {
  border: 1px solid #d8dee4;
  padding: 7px 8px;
  vertical-align: top;
  line-height: 1.5;
  overflow-wrap: anywhere;
}
th {
  background: #eef2f7;
  color: #111827;
  font-weight: 600;
}
td code,
th code {
  font-size: 0.88em;
}
.part-title,
.chapter-title {
  break-before: page;
}
h2.chapter-title {border-top: 3px solid #226078; padding-top: 1em;}
h3 {color: #174958;}
h1, h2, h3, h4, p, li {overflow-wrap: anywhere;}
h1, h2, h3, h4 {break-after: avoid;}
pre, tr, li {break-inside: avoid;}
pre.language-text {border-left: 3px solid #277367;}
@media (max-width: 540px) {
  main {padding: 24px 16px;}
  h1:first-child {font-size: 1.8rem;}
  table {min-width: 440px;}
}
@media print {
  body {
    background: white;
  }
  main {
    max-width: none;
    padding: 0;
  }
  @page {
    margin: 18mm;
  }
}
"""
    return (
        "<!doctype html>\n"
        '<html lang="zh-CN">\n'
        "<head>\n"
        '  <meta charset="utf-8">\n'
        '  <meta name="viewport" content="width=device-width, initial-scale=1">\n'
        f"  <title>{html.escape(title)}</title>\n"
        f"  <style>{css}</style>\n"
        "</head>\n"
        "<body>\n"
        "<main>\n"
        + "\n".join(body)
        + "\n</main>\n</body>\n</html>\n"
    )


def register_pdf_fonts() -> None:
    regular = Path("/usr/share/fonts/google-noto-cjk/NotoSansCJKsc-Regular.otf")
    bold = Path("/usr/share/fonts/google-noto-cjk/NotoSansCJKsc-Bold.otf")
    mono = Path("/usr/share/fonts/google-noto-cjk/NotoSansMonoCJKsc-Regular.otf")
    try:
        pdfmetrics.registerFont(TTFont(FONT_REGULAR, str(regular)))
        pdfmetrics.registerFont(TTFont(FONT_BOLD, str(bold)))
        pdfmetrics.registerFont(TTFont(FONT_MONO, str(mono)))
    except Exception:
        pdfmetrics.registerFont(UnicodeCIDFont("STSong-Light"))
        globals()["FONT_REGULAR"] = "STSong-Light"
        globals()["FONT_BOLD"] = "STSong-Light"
        globals()["FONT_MONO"] = "STSong-Light"


def pdf_html(markdown: str, title: str) -> str:
    base = markdown_to_html(markdown)
    if "<h3>练习：" in base:
        base = base.replace("<h3>练习：", '<section class="exercise"><h3>练习：', 1)
        base = base.replace("</main>", "</section></main>", 1)
    extra_css = """
@page {
  size: A4;
  margin: 23mm 22mm 23mm 22mm;
}
body {
  background: white;
}
main {
  max-width: none;
  padding: 0;
}
h1:first-child {
  margin-top: 0;
}
h1, h2.chapter-title, h1.part-title {
  break-before: auto;
}
pre {
  padding: 9px 13px;
  white-space: pre-wrap;
  overflow-wrap: anywhere;
}
"""
    extra_css += """
p, li {font-size: 15px; line-height: 1.68; orphans: 2; widows: 2;}
h2.chapter-title {margin: 0 0 1em;}
h3 {margin-top: 1.3em;}
.table-wrap {overflow: visible;}
table {break-inside: avoid;}
p:has(+ pre) {break-after: avoid;}
.exercise {break-inside: avoid;}
.exercise li {font-size: 13px; line-height: 1.5;}
a {text-decoration: none;}
pre code {font-size: 12px; line-height: 1.48;}
"""
    return base.replace("</style>", extra_css + "\n</style>").replace(
        f"<title>{html.escape(BOOK_FULL_TITLE)}</title>",
        f"<title>{html.escape(title)}</title>",
    )


def chrome_to_pdf(html_path: Path, pdf_path: Path) -> None:
    subprocess.run(
        [
            "google-chrome",
            "--headless",
            f"--user-data-dir={html_path.parent / 'chrome'}",
            "--disable-background-networking",
            "--disable-gpu",
            "--no-sandbox",
            "--no-pdf-header-footer",
            f"--print-to-pdf={pdf_path}",
            html_path.resolve().as_uri(),
        ],
        check=True,
        timeout=90,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )


def render_markdown_pdf(markdown: str, title: str, tmpdir: Path, name: str) -> Path:
    html_path = tmpdir / f"{name}.html"
    pdf_path = tmpdir / f"{name}.pdf"
    html_path.write_text(pdf_html(markdown, title), encoding="utf-8")
    chrome_to_pdf(html_path, pdf_path)
    return pdf_path


def page_count(path: Path) -> int:
    return len(PdfReader(str(path)).pages)


def render_title_pdf(path: Path) -> None:
    register_pdf_fonts()
    c = canvas.Canvas(str(path), pagesize=A4)
    c.setFillColor(colors.HexColor("#111827"))
    c.setFont(FONT_BOLD, 34)
    c.drawString(35 * mm, 218 * mm, BOOK_TITLE)
    c.setFont(FONT_REGULAR, 18)
    c.setFillColor(colors.HexColor("#334155"))
    c.drawString(35 * mm, 202 * mm, BOOK_SUBTITLE)

    c.setStrokeColor(colors.HexColor("#94a3b8"))
    c.setLineWidth(0.8)
    c.line(35 * mm, 188 * mm, 160 * mm, 188 * mm)

    c.setFillColor(colors.HexColor("#475569"))
    c.setFont(FONT_REGULAR, 11)
    c.drawString(35 * mm, 156 * mm, f"{AUTHOR_NAME} / {AUTHOR_EMAIL}")
    c.drawString(35 * mm, 148 * mm, PROJECT_URL)
    c.linkURL(PROJECT_URL, (35 * mm, 147 * mm, 142 * mm, 152 * mm))
    c.drawString(35 * mm, 140 * mm, EDITION)

    c.setFillColor(colors.HexColor("#e2e8f0"))
    c.roundRect(116 * mm, 44 * mm, 60 * mm, 86 * mm, 6, fill=1, stroke=0)
    c.setFillColor(colors.HexColor("#64748b"))
    c.setFont(FONT_MONO, 8)
    y = 116 * mm
    for line in [
        "PEP 343",
        "Status: Final",
        "Type: Standards Track",
        "Python-Version: 2.5",
        "+ design notes",
        "- rejected syntax",
        "Rationale:",
        "  readable code",
    ]:
        c.drawString(124 * mm, y, line)
        y -= 7 * mm
    c.showPage()
    c.save()


def render_cover_pdf(path: Path) -> None:
    c = canvas.Canvas(str(path), pagesize=A4)
    if COVER_IMAGE.exists():
        image = ImageReader(str(COVER_IMAGE))
        image_width, image_height = image.getSize()
        image_ratio = image_width / image_height
        page_ratio = PAGE_WIDTH / PAGE_HEIGHT
        if image_ratio > page_ratio:
            draw_height = PAGE_HEIGHT
            draw_width = draw_height * image_ratio
            x = (PAGE_WIDTH - draw_width) / 2
            y = 0
        else:
            draw_width = PAGE_WIDTH
            draw_height = draw_width / image_ratio
            x = 0
            y = (PAGE_HEIGHT - draw_height) / 2
        c.drawImage(image, x, y, width=draw_width, height=draw_height, mask="auto")
    c.showPage()
    c.save()


def fit_text(text: str, font_name: str, size: float, max_width: float) -> str:
    if pdfmetrics.stringWidth(text, font_name, size) <= max_width:
        return text
    clipped = text
    while clipped and pdfmetrics.stringWidth(clipped + "...", font_name, size) > max_width:
        clipped = clipped[:-1]
    return clipped + "..."


def wrap_text(text: str, font_name: str, size: float, max_width: float) -> list[str]:
    lines: list[str] = []
    current = ""
    for char in text:
        candidate = current + char
        if pdfmetrics.stringWidth(candidate, font_name, size) <= max_width:
            current = candidate
        else:
            if current:
                lines.append(current)
            current = char
    if current:
        lines.append(current)
    return lines


def draw_toc_line(
    c: canvas.Canvas,
    title: str,
    page_number: int,
    x: float,
    y: float,
    width: float,
    font_name: str,
    size: float,
    level: int,
) -> tuple[float, float, float, float]:
    indent = 0 if level == 0 else 8 * mm
    c.setFont(font_name, size)
    c.setFillColor(colors.HexColor("#111827"))
    title_x = x + indent
    page_text = str(page_number)
    page_width = pdfmetrics.stringWidth(page_text, font_name, size)
    page_x = x + width - page_width
    title_max = page_x - title_x - 18 * mm
    clean_title = fit_text(title.replace("`", ""), font_name, size, title_max)
    c.drawString(title_x, y, clean_title)
    c.drawRightString(x + width, y, page_text)

    title_width = pdfmetrics.stringWidth(clean_title, font_name, size)
    dot_start = title_x + title_width + 3 * mm
    dot_end = page_x - 3 * mm
    if dot_end > dot_start:
        c.saveState()
        c.setStrokeColor(colors.HexColor("#94a3b8"))
        c.setLineWidth(0.8)
        c.setDash(1.0, 2.0)
        c.line(dot_start, y + 1.5, dot_end, y + 1.5)
        c.restoreState()

    return (title_x, y - 2 * mm, x + width, y + 5 * mm)


def render_toc_pdf(
    path: Path,
    entries: list[tuple[str, int, int]],
    toc_start_page: int,
) -> list[TocLink]:
    register_pdf_fonts()
    c = canvas.Canvas(str(path), pagesize=A4)
    links: list[TocLink] = []
    margin_x = 28 * mm
    top = PAGE_HEIGHT - 32 * mm
    bottom = 28 * mm
    width = PAGE_WIDTH - 2 * margin_x
    y = top
    toc_page_index = 0

    c.setFont(FONT_BOLD, 24)
    c.setFillColor(colors.HexColor("#111827"))
    c.drawString(margin_x, y, "目录")
    y -= 16 * mm

    for title, target_page, level in entries:
        if y < bottom:
            c.showPage()
            toc_page_index += 1
            y = top
        font_name = FONT_BOLD if level == 0 else FONT_REGULAR
        size = 12 if level == 0 else 10
        if level == 0 and y != top:
            y -= 2 * mm
        rect = draw_toc_line(c, title, target_page, margin_x, y, width, font_name, size, level)
        links.append(TocLink(toc_start_page + toc_page_index, rect, target_page))
        y -= 8 * mm if level == 0 else 6.3 * mm

    c.showPage()
    c.save()
    return links


def make_overlay(page_width: float, page_height: float, header: str, page_number: int) -> PdfReader:
    register_pdf_fonts()
    buffer = io.BytesIO()
    c = canvas.Canvas(buffer, pagesize=(page_width, page_height))
    c.setFillColor(colors.HexColor("#64748b"))
    c.setFont(FONT_REGULAR, 8)
    show_return = header not in ("目录", "前言")
    header = f"{header}  ·  {EDITION}"
    safe_header = fit_text(header.replace("`", ""), FONT_REGULAR, 8, page_width - 44 * mm)
    c.drawRightString(page_width - 18 * mm, page_height - 11 * mm, safe_header)
    c.setStrokeColor(colors.HexColor("#e2e8f0"))
    c.setLineWidth(0.4)
    c.line(18 * mm, page_height - 15 * mm, page_width - 18 * mm, page_height - 15 * mm)
    c.setFillColor(colors.HexColor("#64748b"))
    c.drawRightString(page_width - 18 * mm, 10 * mm, str(page_number))
    if show_return:
        c.drawString(18 * mm, 10 * mm, "返回目录")
    c.save()
    buffer.seek(0)
    return PdfReader(buffer)


def add_link(writer: PdfWriter, source_page: int, rect: tuple[float, float, float, float], target_page: int) -> None:
    target_ref = writer.pages[target_page - 1].indirect_reference
    annotation = DictionaryObject()
    annotation.update(
        {
            NameObject("/Type"): NameObject("/Annot"),
            NameObject("/Subtype"): NameObject("/Link"),
            NameObject("/Rect"): ArrayObject([FloatObject(v) for v in rect]),
            NameObject("/Border"): ArrayObject([NumberObject(0), NumberObject(0), NumberObject(0)]),
            NameObject("/A"): DictionaryObject(
                {
                    NameObject("/S"): NameObject("/GoTo"),
                    NameObject("/D"): ArrayObject([target_ref, NameObject("/Fit")]),
                }
            ),
        }
    )
    writer.add_annotation(page_number=source_page - 1, annotation=annotation)


def build_pdf_book() -> None:
    parts = parse_toc()
    FINAL_BOOK_DIR.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="pep-book-pdf-") as tmp:
        tmpdir = Path(tmp)
        cover_pdf = tmpdir / "cover.pdf"
        has_cover = COVER_IMAGE.exists()
        if has_cover:
            render_cover_pdf(cover_pdf)

        title_pdf = tmpdir / "title.pdf"
        render_title_pdf(title_pdf)

        preface_pdf = render_markdown_pdf(read_text(PREFACE_FILE), "前言", tmpdir, "preface")
        preface_pages = page_count(preface_pdf)
        front_pages = 1 + (1 if has_cover else 0)

        body_segments: list[PdfSegment] = []
        for part_index, part in enumerate(parts, start=1):
            part_markdown = f"# {part.title}\n\n{part.intro}\n"
            part_pdf = render_markdown_pdf(part_markdown, part.title, tmpdir, f"part-{part_index:02d}")
            body_segments.append(
                PdfSegment(part.title, part_pdf, page_count(part_pdf), part.title, 0)
            )
            for chapter in part.chapters:
                chapter_pdf = render_markdown_pdf(
                    transform_chapter(chapter),
                    f"第 {chapter.number} 章 {chapter.title}",
                    tmpdir,
                    f"chapter-{chapter.number:02d}",
                )
                body_segments.append(
                    PdfSegment(
                        f"第 {chapter.number} 章 {chapter.title}",
                        chapter_pdf,
                        page_count(chapter_pdf),
                        f"第 {chapter.number} 章 {chapter.title}",
                        1,
                    )
                )

        toc_pages = 1
        toc_links: list[TocLink] = []
        toc_pdf = tmpdir / "toc.pdf"
        segments_with_starts: list[PdfSegment] = []
        for _ in range(5):
            body_start = front_pages + preface_pages + toc_pages + 1
            page_cursor = body_start
            segments_with_starts = []
            toc_entries: list[tuple[str, int, int]] = []
            for segment in body_segments:
                segment = PdfSegment(
                    segment.title,
                    segment.path,
                    segment.pages,
                    segment.toc_title,
                    segment.toc_level,
                    page_cursor,
                )
                segments_with_starts.append(segment)
                toc_entries.append((segment.toc_title, page_cursor, segment.toc_level))
                page_cursor += segment.pages
            toc_links = render_toc_pdf(toc_pdf, toc_entries, toc_start_page=front_pages + preface_pages + 1)
            new_toc_pages = page_count(toc_pdf)
            if new_toc_pages == toc_pages:
                break
            toc_pages = new_toc_pages

        header_by_page: dict[int, str] = {}
        preface_start = front_pages + 1
        for page in range(preface_start, preface_start + preface_pages):
            header_by_page[page] = "前言"
        toc_start = front_pages + preface_pages + 1
        for page in range(toc_start, toc_start + toc_pages):
            header_by_page[page] = "目录"
        for segment in segments_with_starts:
            for page in range(segment.start_page, segment.start_page + segment.pages):
                header_by_page[page] = segment.title

        writer = PdfWriter()
        pdf_paths = ([cover_pdf] if has_cover else []) + [title_pdf, preface_pdf, toc_pdf] + [
            segment.path for segment in segments_with_starts
        ]
        for pdf_path in pdf_paths:
            reader = PdfReader(str(pdf_path))
            for source_page in reader.pages:
                writer.add_page(source_page)

        for index, page in enumerate(writer.pages, start=1):
            if index <= front_pages:
                continue
            width = float(page.mediabox.width)
            height = float(page.mediabox.height)
            overlay = make_overlay(width, height, header_by_page.get(index, ""), index)
            page.merge_page(overlay.pages[0])

        writer.add_metadata({"/Title": f"{BOOK_FULL_TITLE} · {EDITION}", "/Author": AUTHOR_NAME})
        writer.add_outline_item("前言", preface_start - 1)
        writer.add_outline_item("目录", toc_start - 1)
        part_outline = None
        for segment in segments_with_starts:
            label = segment.title.replace("`", "")
            if segment.toc_level == 0:
                part_outline = writer.add_outline_item(label, segment.start_page - 1)
            else:
                writer.add_outline_item(label, segment.start_page - 1, parent=part_outline)

        for page_number in range(toc_start + toc_pages, len(writer.pages) + 1):
            add_link(writer, page_number, (18 * mm, 6 * mm, 38 * mm, 14 * mm), toc_start)
        for link in toc_links:
            add_link(writer, link.toc_page, link.rect, link.target_page)

        with FULL_PDF.open("wb") as f:
            writer.write(f)


def write_outputs(build_pdf: bool) -> None:
    FINAL_BOOK_DIR.mkdir(parents=True, exist_ok=True)
    markdown = build_markdown()
    FULL_MD.write_text(markdown, encoding="utf-8")
    FULL_HTML.write_text(markdown_to_html(markdown), encoding="utf-8")

    if build_pdf:
        build_pdf_book()


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--pdf", action="store_true", help="also build PDF through headless Chrome")
    args = parser.parse_args()
    write_outputs(build_pdf=args.pdf)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
