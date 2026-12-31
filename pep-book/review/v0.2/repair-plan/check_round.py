"""Verify the ledgers against the local candidate; distinguish evidence from approval."""

import argparse
from collections import Counter
import re
import sys

from check_plan import PLAN, REVIEW, ROOT, digest, read_rows
from index_claims import elements, inputs


EVIDENCE = PLAN / "evidence"


def require(condition, detail):
    if not condition:
        raise SystemExit(detail)


def verify_claims():
    claims = read_rows(EVIDENCE / "claims.csv")
    sources = {unit: (path, digest(path)) for unit, path in inputs()}
    require({row["单元"] for row in claims} == set(sources), "missing or unexpected sources")
    ids = set()
    expected_elements = {}
    for unit, (path, _) in sources.items():
        sequence = Counter()
        for anchor, kind, value, ref in elements(path, path.read_text(), unit):
            if unit == "generated" and (kind not in ("标题", "文字") or not re.search(
                    r"^# |^## 第 |^<a id=|\]\(#", value)):
                continue
            sequence[anchor] += 1
            key = f"{unit}:{anchor}.{sequence[anchor]}"
            claim = f"PEP {ref[0]} {ref[1]}: {value}" if kind == "资料" else value
            expected_elements[key] = kind, value[:64], claim
    unresolved = Counter()
    pending_units = set()
    for row in claims:
        unit, key = row["单元"], row["元素号"]
        path, expected = sources[unit]
        require(key not in ids and key.startswith(unit + ":" + row["行"] + "."), key)
        ids.add(key)
        require(row["文件摘要"] == expected and row["文件"] == str(path.relative_to(ROOT)), key)
        require(expected_elements.get(key) == (row["类别"], row["短引"], row["主张或推理"]), key)
        if row["类别"] == "排版" or unit == "generated":
            expected_label = "纯排版" if row["类别"] == "排版" else "成书导航校验；正文见原单元"
            require(row["结论"] == expected_label, key)
            continue
        fields = ["来源小节或实验号", "适用条件", "复核人", "日期", "主张或推理"]
        if row["结论"] == "字段一致":
            require(row["类别"] == "资料" and "api/peps.json #" in row["来源小节或实验号"], key)
        else:
            fields.append("相反证据或实测")
        if row["结论"] not in ("字段一致", "逐项通过") or not all(row[field].strip() for field in fields):
            unresolved[row["结论"]] += 1
            pending_units.add(unit)
    missing = expected_elements.keys() - ids
    require(not missing, f"缺失元素：{sorted(missing)[:5]}")
    print("索引", len(ids), "条；文件", len(sources), "份；摘要、编号、类别、短引和原文一致")
    return unresolved, pending_units


def verify_book():
    sys.path.insert(0, str(ROOT / "pep-book/tools"))
    import build_book

    markdown = build_book.build_markdown()
    require(markdown == build_book.FULL_MD.read_text(), "合订 Markdown 与当前源稿不一致")
    require(build_book.markdown_to_html(markdown) == build_book.FULL_HTML.read_text(),
            "HTML 与当前合订稿不一致")
    parts = build_book.parse_toc()
    require(len(parts) == 7 and all(150 <= len(part.intro) <= 300 for part in parts), "分部导读")
    chapters = {chapter.number: chapter.path for part in parts for chapter in part.chapters}
    for row in read_rows(REVIEW / "chapters.csv"):
        unit = row["章号"]
        path = chapters[int(unit[1:])]
        require(path == ROOT / row["原章路径"], unit)
        source = path.read_text()
        require(source.count("## 练习：") == source.count("对照答案：") == 1, unit)
        note = (EVIDENCE / f"{unit}.md").read_text()
        anchor = re.search(r"^改后：L(\d+) (.+)$", note, re.M)
        require(anchor and anchor[2] == source.splitlines()[int(anchor[1]) - 1], f"{unit} 改后短引")
        require(f"二轮 L{anchor[1]}" in row["新版结果与位置"], f"{unit} 章节表")
    entries = re.findall(r"(\d+) → ([\d、]+)", build_book.PREFACE_FILE.read_text())
    require(len(entries) == len(dict(entries)) == 64, "前言 PEP 索引")
    for number, refs in entries:
        for chapter in refs.split("、"):
            source = chapters[int(chapter)].read_text()
            require(re.search(rf"(?<!\d)0*{number}(?!\d)", source), f"PEP {number} → {chapter}")
    print("七部导读、50 章与练习、64 个 PEP 入口、合订 Markdown 和 HTML 与源稿一致")


def verify_questions():
    original = [row for row in read_rows(REVIEW / "execution/readthrough.csv") if row["版次"] == "v0.2"]
    current = read_rows(EVIDENCE / "readthrough.csv")
    require(len(original) == len(current) == 68, "expected 68 tasks")
    for old, new in zip(original, current):
        for field in ("任务号", "题面", "判据"):
            require(old[field] == new[field], old["任务号"])
        require(old["编辑从书内能得出的判断"] == new["改前回答"], old["任务号"])
        require(all(new.values()) and new["提示"] == "无额外提示" and new["本轮结论"] == "案头可推导", old["任务号"])
        for chapter, line in re.findall(r"C(\d+):L(\d+)", new["改后定位"]):
            path = next((ROOT / "pep-book/final/book/chapters").glob(chapter + "-*.md"))
            require(path.read_text().splitlines()[int(line) - 1].startswith("#"), new["改后定位"])
    print("题面和判据未变，68 条记录完整")


def verify_scores(pending_units):
    scores = read_rows(EVIDENCE / "scores.csv")
    expected = {f"C{number:02}" for number in range(1, 51)} | {f"W{number:03}" for number in range(1, 51)}
    require(len(scores) == 100 and {row["单元"] for row in scores} == expected, "expected 100 ratings")
    failed = Counter()
    for row in scores:
        unit = row["单元"]
        values = [int(row[field]) for field in "ABCDE"]
        require(all(row.values()), f"{unit} 评分缺项")
        require(sum(values) == int(row["合计"]) and all(1 <= value <= 5 for value in values), unit)
        book = unit.startswith("C")
        if unit in pending_units:
            require(values[1 if book else 3] <= 3, f"{unit} 未全验，准确性不得高于 3")
        if min(values) < 3 or sum(values) < (21 if book else 20) or (book and values[1] < 4):
            failed[unit[0]] += 1
    print("未过分项或总分门槛", dict(failed))
    return failed


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--require-signoff", action="store_true")
    options = parser.parse_args()
    pending, pending_units = verify_claims()
    verify_book()
    verify_questions()
    failed = verify_scores(pending_units)
    for folder in ("G3", "G3/clean"):
        checks = (EVIDENCE / folder / "outputs.sha256").read_text().splitlines()
        require(len(checks) == 3, "expected three outputs")
        for line in checks:
            expected, path = line.split(maxsplit=1)
            require(digest(ROOT / path) == expected, path)
    print("两次构建摘要与当前成品相符")
    print("I19 未逐项签核", pending.total(), dict(pending))
    if options.require_signoff:
        tickets = [row["编号"] for row in read_rows(REVIEW / "issues.csv") if row["执行状态"] != "已验收"]
        require(not (pending or failed or tickets), f"不满足终审要求：{tickets}")


if __name__ == "__main__":
    main()
