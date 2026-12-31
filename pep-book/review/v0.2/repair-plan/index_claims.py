"""Build a line-addressed review ledger without treating unverified text as approved."""

import argparse
import ast
from collections import Counter
import csv
from difflib import SequenceMatcher
import hashlib
import json
from pathlib import Path
import re


PLAN = Path(__file__).resolve().parent
ROOT = PLAN.parents[3]
RECORDS = PLAN / "evidence"
FIELDS = {"Title": "title", "Type": "type", "Status": "status", "Python-Version": "python_version",
          "Topic": "topic", "Author": "authors", "Created": "created", "Requires": "requires",
          "Replaces": "replaces", "Superseded-By": "superseded_by"}
CHAPTERS = list(csv.DictReader((PLAN.parent / "chapters.csv").open()))
META = ROOT / "pep-book/book-meta"


def inputs():
    for num, row in enumerate(CHAPTERS, 1):
        yield row["章号"], ROOT / row["原章路径"]
        yield f"W{num:03}", ROOT / row["原配套文章"]
    for path in sorted(META.iterdir()):
        if path.suffix in {".md", ".txt"}:
            yield path.stem, path
    yield "generated", ROOT / "pep-book/final/book/full-book.md"


def elements(path, text, unit):
    numbers = []
    fence = None
    counts = Counter()
    lines = text.splitlines()
    for index, line in enumerate(lines, 1):
        anchor = f"L{index}"
        if line.startswith(chr(96) * 3):
            if fence is None:
                language = line[3:]
                counts[language] += 1
                fence = f"{unit}-{language}{counts[language]}"
                start = index
            else:
                yield f"L{start}-{index}", "代码", "\n".join(lines[start-1:index]), fence
                fence = None
            continue
        if fence:
            continue
        if not line.strip() or re.fullmatch(r"[ |:-]+", line):
            yield anchor, "排版", line, None
            continue
        if line.startswith("|"):
            cells = [item.strip() for item in re.split(r"(?<!\\)\|", line.strip("|"))]
            if cells[0] == "字段":
                numbers = [cell[4:] for cell in cells[1:] if re.fullmatch("PEP [0-9]+", cell)]
            if cells[0] == "PEP" and cells[1].isdigit():
                numbers = [cells[1]]
            for offset, cell in enumerate(cells):
                if offset and cells[0] in FIELDS and len(numbers) == len(cells)-1:
                    yield anchor, "资料", cell, (numbers[offset-1], cells[0])
                elif unit == "C50" and offset and len(cells) == 3 and cells[0].isdigit():
                    yield anchor, "资料", cell, (cells[0], ("", "Title", "Status")[offset])
                else:
                    yield anchor, "表项", cell, None
            continue
        if unit.startswith("W"):
            if match := re.fullmatch(r"PEP: (\d+)", line):
                numbers = [match[1]]
            field, sep, value = line.partition(": ")
            if numbers and sep and field in FIELDS:
                yield anchor, "资料", value, (numbers[0], field)
                continue
        if line.startswith("#") or index == 1:
            yield anchor, "标题", line, None
            continue
        if unit.startswith("W") and (line.startswith(" ") or not re.search("[一-龥]", line)) and "https:" not in line:
            yield anchor, "配套片段", line, None
            continue
        for fragment in re.split(r"(?<=[。！？；])", line):
            if fragment.strip():
                yield anchor, "文字", fragment, None
    assert not fence, path


def normalize(value):
    return re.sub(r"[\\`'’‘“”\"\s]", "", str(value).removeprefix("PEP ")).lower()


def article_lines():
    checked = set()
    for line in (RECORDS / "G3/articles.log").read_text().splitlines():
        if not re.match(r"W\d{3} ", line):
            continue
        unit, spans = line.split(" ", 1)
        if unit == "W011":
            spans = spans.partition(" [")[0]
        parsed = ast.literal_eval(spans)
        for start, stop in ([parsed] if isinstance(parsed[0], int) else parsed):
            checked.update((unit, number) for number in range(start, stop + 1))
    return checked


def analyze(unit, path, text, index, links, runs, checked):
    digest = hashlib.sha256(text.encode()).hexdigest()
    counters = Counter()
    covered = set()
    if unit.startswith(("C", "W")):
        chapter = f"C{int(unit[1:]):02}"
        note = (RECORDS / f"{chapter}.md").read_text()
        prefix = "改后：" if unit.startswith("C") else "文章："
        excerpt = next(line for line in note.splitlines() if line.startswith(prefix))
    for anchor, kind, value, ref in elements(path, text, unit):
        first, *last = map(int, anchor[1:].split("-"))
        covered.update(range(first, (last or [first])[0]+1))
        counters[anchor] += 1
        key = f"{unit}:{anchor}.{counters[anchor]}"
        source = ""
        contrary = ""
        conclusion = "待语义核验"
        reviewer = ""
        claim = value
        condition = ""
        if kind == "排版":
            conclusion = "纯排版"
        elif kind == "资料":
            number, field = ref
            source = f"https://peps.python.org/api/peps.json #{number}.{FIELDS[field]}"
            expected = index[number][FIELDS[field]]
            claim = f"PEP {number} {field}: {value}"
            condition = "索引快照；不推断历史因果"
            if normalize(expected) == normalize(value):
                conclusion = "字段一致"
                reviewer = "索引比对"
            else:
                conclusion = "待查字段"
                contrary = str(expected)
        elif kind == "代码" and ref in runs and unit.startswith("C"):
            source = f"G3/fences.log {ref}"
            condition = "execution/audit.py；宿主和扩展用例另见 G3"
            contrary = runs[ref]
            conclusion = "有运行或分类记录，待逐项对读"
        elif (unit, first) in checked:
            source = f"G3/articles.log {unit}；check_articles.py"
            condition = "CPython 3.11.13；同组按打印区间拼接或给出实参"
            conclusion = "片段已运行，待逐项对读"
        elif unit.startswith(("C", "W")):
            if re.search(rf"\b{anchor} ", excerpt) and kind in ("文字", "表项") and value.strip() in excerpt:
                source = f"{chapter}.md 原证、实测、复核"
                condition = "本轮章题或文章联查点"
                conclusion = "定位已复核"
                reviewer = "Codex"
            if value.strip() and "https://" in value:
                found = [url for url in re.findall(r"https://[a-zA-Z0-9./_#@%-]+", value)
                         if links.get(url) == 200]
                if found:
                    source = "G3/links.json " + " ".join(found)
                    conclusion = "链接可达，待对读"
        yield [key, unit, str(path.relative_to(ROOT)), digest, anchor, kind, value[:64], claim,
               condition, source, "2026-12-30", contrary, conclusion, reviewer]
    assert covered == set(range(1, len(text.splitlines())+1)), unit


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("snapshot", type=Path)
    parser.add_argument("peps", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    api = json.loads(args.peps.read_text())
    links = json.loads((RECORDS / "G3/links.json").read_text())
    runs = {line.split()[0]: line.partition(" ")[2] for line in
            (RECORDS / "G3/fences.log").read_text().splitlines() if re.match(r"C\d\d-\w+ ", line)}
    checked = article_lines()
    ids = set()
    counts = Counter()
    with (args.output / "claims.csv").open("x", newline="") as claims, (
            args.output / "changes.csv").open("x", newline="") as changes:
        ledger = csv.writer(claims, lineterminator="\n")
        delta = csv.writer(changes, lineterminator="\n")
        ledger.writerow("元素号 单元 文件 文件摘要 行 类别 短引 主张或推理 适用条件 来源小节或实验号 日期 相反证据或实测 结论 复核人".split())
        delta.writerow("单元 路径 原行 新行 操作 改前 改后".split())
        for unit, path in inputs():
            text = path.read_text()
            relative = path.relative_to(ROOT)
            if unit != "generated":
                before = (args.snapshot / relative).read_text().splitlines()
                after = text.splitlines()
                matcher = SequenceMatcher(None, before, after, autojunk=False)
                for action, left, stop, right, end in matcher.get_opcodes():
                    if action != "equal":
                        delta.writerow([unit, relative, f"{left+1}:{stop}" if left < stop else "-",
                                        f"{right+1}:{end}" if right < end else "-", action,
                                        "\n".join(before[left:stop]), "\n".join(after[right:end])])
            for row in analyze(unit, path, text, api, links, runs, checked):
                if unit == "generated":
                    if row[5] not in ("标题", "文字") or not re.search(
                            r"^# |^## 第 |^<a id=|\]\(#", row[7]):
                        continue
                    row[9] = "G3/navigation.log、html.log"
                    row[12] = "成书导航校验；正文见原单元"
                assert row[0] not in ids
                ids.add(row[0])
                counts[row[-2]] += 1
                if row[-2] == "待查字段":
                    print(row[0], row[7], row[-3])
                ledger.writerow(row)
    if counts["待查字段"]:
        raise SystemExit("PEP field mismatch")
    print(len(ids), counts)


if __name__ == "__main__":
    main()
