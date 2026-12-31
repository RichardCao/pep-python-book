"""Index paragraphs, table rows and fences in both editions for editorial review."""

import csv
from difflib import SequenceMatcher
from pathlib import Path
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[4]


def blocks(source):
    lines = source.splitlines()
    index = 0
    while index < len(lines):
        if not lines[index].strip():
            index += 1
            continue
        start = index
        line = lines[index]
        index += 1
        if line.startswith(chr(96) * 3):
            kind = line[3:] or "fence"
            while index < len(lines) and lines[index] != chr(96) * 3:
                index += 1
            index += 1
        elif line.startswith("|"):
            kind = "表行"
        elif line.startswith("#"):
            kind = "标题"
        else:
            kind = "段落"
        yield start + 1, kind, "\n".join(lines[start:index])


def review(path, identity, writer):
    relative = str(path.relative_to(ROOT))
    original = subprocess.check_output(["git", "show", f"be2772b:{relative}"], cwd=ROOT, text=True)
    before = list(blocks(original))
    after = list(blocks(path.read_text()))
    matcher = SequenceMatcher(None, [row[2] for row in before], [row[2] for row in after], autojunk=False)
    for action, left, stop, right, end in matcher.get_opcodes():
        count = max(stop-left, end-right)
        for position in range(count):
            old = before[left+position] if left+position < stop else None
            new = after[right+position] if right+position < end else None
            operation = "对齐" if action == "equal" else "替换区"
            if new is None:
                operation = "旧段撤出或并入"
            if old is None:
                operation = "新增或移入"
            fields = []
            for row in (old, new):
                if row:
                    fields.extend((row[0], row[1], " ".join(row[2].split())[:26].rstrip()))
                else:
                    fields.extend(("", "", ""))
            writer.writerow([identity, operation, *fields])


def main():
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(["对象", "机器对齐", "旧行", "旧类别", "旧短引", "新行", "新类别", "新短引"])
    for path in sorted((ROOT / "pep-book/final/book/chapters").glob("*.md")):
        review(path, "C" + path.name[:2], writer)
    for name in ("title.md", "toc.md", "preface.md"):
        review(ROOT / "pep-book/book-meta" / name, name, writer)


if __name__ == "__main__":
    main()
