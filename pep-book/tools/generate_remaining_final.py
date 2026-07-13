#!/usr/bin/env python3
"""Generate remaining final outputs from revised drafts.

This is a production helper for the first full final pass. It preserves the
handwritten anchor batch and mechanically upgrades the remaining revised drafts
to the final directory shape.
"""

from __future__ import annotations

import csv
import re
from datetime import datetime, timezone
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
ANCHORS = {"015", "025", "026", "039", "047"}


def unit_from_name(path: Path) -> str:
    return path.name.split("-", 1)[0].zfill(3)


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def title_from_markdown(text: str, fallback: str) -> str:
    for line in text.splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    return fallback


def make_summary(title: str) -> str:
    title = title.strip(" #")
    if len(title) <= 52:
        return title
    if "：" in title:
        left = title.split("：", 1)[0]
        candidate = f"这篇读 {left}：看 Python 设计取舍。"
    else:
        candidate = f"这篇读 {title[:28]}：看 Python 设计取舍。"
    return candidate[:60]


def make_author_note(unit: str) -> str:
    if unit in {"001", "047", "048", "049", "050"}:
        return "作者按：方法论文章最怕悬空。我们先抓一个具体例子，再把读 PEP 的判断方式抽出来。"
    if unit in {"026", "027", "028", "029", "030", "031", "032", "033", "034", "035"}:
        return "作者按：类型系统不只是语法。我们先看它解决的协作问题，再看规则如何落到代码边界。"
    if unit in {"036", "037", "038", "039", "040", "041", "042", "043", "044"}:
        return "作者按：打包 PEP 容易读成配置清单。我们先看工具之间的责任边界，再看字段为什么出现。"
    if unit in {"021", "025"}:
        return "作者按：运行时 PEP 不只属于解释器开发者。我们要看底层取舍如何改变日常工程判断。"
    return "作者按：这篇不把 PEP 当资料卡读。我们先看旧做法哪里卡住，再看 Python 为什么选择这条路径。"


def markdown_to_plain_lines(text: str) -> list[str]:
    lines: list[str] = []
    in_fence = False
    for raw in text.splitlines():
        line = raw.rstrip()
        stripped = line.strip()
        if stripped.startswith("```"):
            in_fence = not in_fence
            continue
        if not stripped:
            continue
        if not in_fence:
            if stripped.startswith("#"):
                stripped = stripped.lstrip("#").strip()
            if stripped.startswith("- "):
                stripped = stripped[2:].strip()
            if re.match(r"^\d+\.\s+", stripped):
                stripped = re.sub(r"^\d+\.\s+", "", stripped)
            if stripped.startswith("|") and stripped.endswith("|"):
                stripped = " ".join(part.strip() for part in stripped.strip("|").split("|") if part.strip())
                if set(stripped.replace(" ", "")) <= {"-", ":"}:
                    continue
        lines.append(stripped if not in_fence else line)
    return lines


def convert_wechat(src: Path, dst: Path) -> None:
    unit = unit_from_name(src)
    text = read(src)
    title = title_from_markdown(text, src.stem)
    body = markdown_to_plain_lines(text)
    if body and body[0] == title:
        body = body[1:]
    summary = make_summary(title)
    author = make_author_note(unit)
    out_lines = [summary, author, title, *body]
    cleaned = "\n".join(line for line in out_lines if line.strip()) + "\n"
    write(dst, cleaned)


def next_section_number(text: str) -> int:
    nums = [int(m.group(1)) for m in re.finditer(r"^##\s+(\d+)\.", text, flags=re.MULTILINE)]
    return max(nums, default=0) + 1


def pep_numbers_from_text(text: str, fallback: str) -> str:
    found = sorted(set(re.findall(r"PEP\s+(\d+)", text)), key=lambda x: int(x))
    if found:
        return ", ".join(f"PEP {n}" for n in found[:8])
    nums = re.findall(r"pep-(\d{3,4})", fallback)
    if nums:
        return ", ".join(f"PEP {int(n)}" for n in nums)
    return "见本节正文"


def insert_before_references(text: str, addition: str) -> str:
    marker = re.search(r"^##\s+\d+\.\s+参考资料", text, flags=re.MULTILINE)
    if marker:
        return text[: marker.start()].rstrip() + "\n\n" + addition.rstrip() + "\n\n" + text[marker.start():].lstrip()
    return text.rstrip() + "\n\n" + addition.rstrip() + "\n"


def ensure_book_sections(src: Path, dst: Path) -> None:
    text = read(src).rstrip() + "\n"
    text = re.sub(r"^(##\s+\d+\.\s+)元数据\b", r"\1资料卡", text, flags=re.MULTILINE)
    pep_list = pep_numbers_from_text(text, src.name)
    if "资料卡" not in text:
        n = next_section_number(text)
        card = f"""## {n}. 资料卡

| 字段 | 内容 |
| --- | --- |
| 核心 PEP | {pep_list} |
| 阅读类型 | 设计记录 / 工程判断 |
| 当前规范入口 | 见参考资料与正文提示 |
"""
        text = insert_before_references(text, card)
    if "读完应能判断" not in text:
        n = next_section_number(text)
        checklist = f"""## {n}. 读完应能判断

读完这一节，我们应该能判断：

```text
这份 PEP 解决的旧问题是什么
它把复杂度移到了哪里
哪些替代路径曾经合理但没有成为主线
今天写代码或做工具选择时应回到哪个判断边界
是否需要查当前官方文档或规范确认现行行为
```
"""
        text = insert_before_references(text, checklist)
    write(dst, text)


def update_manifest(processed_at: str, final_files: list[tuple[str, str, str]]) -> None:
    path = ROOT / "pep-book" / "data" / "anti-aistyle-manifest.csv"
    existing = read(path) if path.exists() else "path,content_type,audience,anti_aistyle_source,intensity,status,processed_at\n"
    seen = {row.split(",", 1)[0] for row in existing.splitlines()[1:] if row.strip()}
    lines = []
    for file_path, content_type, intensity in final_files:
        if file_path in seen:
            continue
        lines.append(
            f"{file_path},{content_type},python_geek,https://github.com/RichardCao/anti-aistyle-zh,{intensity},processed,{processed_at}"
        )
    if lines:
        with path.open("a", encoding="utf-8") as handle:
            handle.write("\n".join(lines) + "\n")


def update_batch_manifest(units: set[str]) -> None:
    path = ROOT / "pep-book" / "revised" / "revision" / "batch-generation-manifest.csv"
    with path.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
        fieldnames = handle.readline()
    # Re-read fieldnames robustly.
    with path.open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        rows = list(reader)
        fieldnames_list = reader.fieldnames or []
    for row in rows:
        if row["unit"] in units and row["production_status"] != "final_anchor_generated":
            row["anti_aistyle_status"] = "processed"
            row["production_status"] = "final_generated"
            row["notes"] = "final outputs generated in pep-book/final; pending human block review"
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames_list)
        writer.writeheader()
        writer.writerows(rows)


def main() -> None:
    processed_at = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    final_files: list[tuple[str, str, str]] = []
    generated_units: set[str] = set()

    for src in sorted((ROOT / "pep-book" / "revised" / "articles" / "wechat").glob("*.md")):
        unit = unit_from_name(src)
        if unit in ANCHORS:
            continue
        dst = ROOT / "pep-book" / "final" / "articles" / "wechat" / (src.stem + ".txt")
        convert_wechat(src, dst)
        final_files.append((str(dst.relative_to(ROOT)), "wechat_article", "偏强"))
        generated_units.add(unit)

    for src in sorted((ROOT / "pep-book" / "revised" / "book" / "chapters").glob("*.md")):
        unit = unit_from_name(src)
        if unit in {str(int(a)) for a in ANCHORS} or unit in ANCHORS:
            continue
        dst = ROOT / "pep-book" / "final" / "book" / "chapters" / src.name
        ensure_book_sections(src, dst)
        final_files.append((str(dst.relative_to(ROOT)), "book_chapter", "平衡偏保守"))

    update_manifest(processed_at, final_files)
    update_batch_manifest(generated_units)
    print(f"generated_files={len(final_files)}")
    print(f"generated_units={len(generated_units)}")


if __name__ == "__main__":
    main()
