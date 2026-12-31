"""Check the repair queue and evidence references, not editorial correctness."""

import argparse
from collections import Counter
import csv
from datetime import date
import hashlib
from pathlib import Path
import re


PLAN = Path(__file__).resolve().parent
REVIEW = PLAN.parent
ROOT = REVIEW.parents[2]
BATCHES = [f"R{number:02}" for number in range(1, 11)]
STATES = {"待执行", "已定位", "修订中", "待复验", "受阻", "重开", "已验收"}
NOTES = ("改前", "改后", "原证", "实测", "文章", "回扫", "复核")


def read_rows(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--baseline", action="store_true")
    mode.add_argument("--through", choices=BATCHES)
    options = parser.parse_args()
    tasks = read_rows(PLAN / "tasks.csv")
    chapters = {row["章号"]: row for row in read_rows(REVIEW / "chapters.csv")}
    issues = {row["编号"]: row for row in read_rows(REVIEW / "issues.csv")}
    errors = []
    counts = Counter(row["批次"] for row in tasks)
    if set(counts) != set(BATCHES) or max(counts.values()) > 6:
        errors.append("批次应为 R01–R10，每批 1–6 章")
    if sorted(row["章号"] for row in tasks) != [f"C{num:02}" for num in range(1, 51)]:
        errors.append("C01–C50 应各出现一次")
    if Counter(row["类别"] for row in tasks) != {"阻断": 12, "需澄清": 14, "需提示": 8, "清楚": 16}:
        errors.append("类别统计偏离逐章审读")
    if sorted(row["阻断单"] for row in tasks if row["阻断单"]) != [f"I{num}" for num in range(20, 32)]:
        errors.append("I20–I31 应各出现一次")
    for row in tasks:
        unit, batch, ticket = row["章号"], row["批次"], row["阻断单"]
        chapter = chapters.get(unit)
        if not chapter or batch not in BATCHES:
            errors.append(f"{unit}: 未知章节或批次 {batch}")
            continue
        level = row["类别"]
        if (batch <= "R03") != (level == "阻断") or (batch >= "R08") != (level == "清楚"):
            errors.append(f"{unit}: 类别与执行阶段不符")
        issue = issues.get(ticket, {})
        if bool(ticket) != (level == "阻断") or ticket and issue.get("章号或范围") != unit:
            errors.append(f"{unit}: 阻断单映射错误")
        if row["状态"] not in STATES or not all(row[field].strip() for field in
                ("基线位置", "动作或保护点", "验证步骤", "通过条件")):
            errors.append(f"{unit}: 状态无效或任务字段缺失")
        book = ROOT / chapter["原章路径"]
        article = ROOT / chapter["原配套文章"]
        if not book.is_file() or not article.is_file():
            errors.append(f"{unit}: 章稿或配套文章缺失")
            continue
        original = row["章稿基线SHA256"], row["文章基线SHA256"]
        current = digest(book), digest(article)
        if options.baseline:
            if current != original or row["基线位置"] not in chapter["新版结果与位置"]:
                errors.append(f"{unit}: 审读基线不一致，先核差异")
            if f"·{level}，" not in chapter["执行状态"]:
                errors.append(f"{unit}: 审读类别不一致")
        if not options.through or batch > options.through:
            continue
        if row["状态"] != "已验收":
            errors.append(f"{batch} {unit}: {row['状态']}")
            continue
        if ticket and issue["执行状态"] != "已验收":
            errors.append(f"{unit}: {ticket} 未关闭")
        if level != "清楚" and current[0] == original[0]:
            errors.append(f"{unit}: 必修章未改")
        disposition = "已同步" if current[1] != original[1] else "无需改"
        if row["文章处理"] != disposition:
            errors.append(f"{unit}: 文章处理与实际差异不符")
        try:
            date.fromisoformat(row["复核日期"])
        except ValueError:
            errors.append(f"{unit}: 缺少有效复核日期")
        if not row["复核人"].strip():
            errors.append(f"{unit}: 缺复核人")
        path = PLAN / "evidence" / f"{unit}.md"
        if not path.is_file():
            errors.append(f"{unit}: 缺少 {path.name}")
            continue
        note = path.read_text(encoding="utf-8")
        for label in NOTES:
            if not re.search(rf"^{label}：[ \t]*\S", note, re.M):
                errors.append(f"{unit}: 缺证据栏 {label}")
        if any(value not in note for value in current):
            errors.append(f"{unit}: 证据未绑定当前章稿和文章，需重验")
    if errors:
        raise SystemExit("\n".join(errors))
    scope = options.through or ("基线" if options.baseline else "计划")
    print(f"{scope} 记录检查通过：50 章、10 批、12 个阻断单。未判定内容质量或发行资格。")


if __name__ == "__main__":
    main()
