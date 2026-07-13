#!/usr/bin/env python3
from __future__ import annotations

import csv
import json
import sys
from collections import Counter
from pathlib import Path
from urllib.request import urlopen


API_URL = "https://peps.python.org/api/peps.json"
ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"
INDEX_CSV = DATA_DIR / "peps-index.csv"
SUMMARY_MD = DATA_DIR / "pep-summary.md"


def pep_url(number: str) -> str:
    return f"https://peps.python.org/pep-{int(number):04d}/"


def reading_level(pep: dict[str, object]) -> str:
    status = str(pep.get("status") or "")
    topic = str(pep.get("topic") or "")
    pep_type = str(pep.get("type") or "")

    important_numbers = {
        "1", "8", "20", "257", "302", "328", "333", "342", "343", "380",
        "384", "387", "393", "405", "420", "427", "440", "451", "484",
        "492", "498", "517", "518", "526", "544", "560", "567", "570",
        "572", "585", "589", "590", "604", "612", "621", "634", "635",
        "636", "646", "654", "660", "673", "684", "695", "703", "723",
        "735", "751",
    }

    number = str(pep.get("number") or "")
    if number in important_numbers:
        return "精读"
    if topic in {"typing", "packaging", "governance"} and status in {"Final", "Accepted", "Active"}:
        return "通读"
    if pep_type == "Process" and status in {"Active", "Final"}:
        return "通读"
    if status in {"Rejected", "Withdrawn", "Superseded", "Deferred"}:
        return "扫读"
    return "通读"


def main() -> int:
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    with urlopen(API_URL, timeout=30) as response:
        raw = json.load(response)

    rows: list[dict[str, str]] = []
    for number, pep in sorted(raw.items(), key=lambda item: int(item[0])):
        row = {
            "number": number,
            "title": str(pep.get("title") or ""),
            "status": str(pep.get("status") or ""),
            "type": str(pep.get("type") or ""),
            "topic": str(pep.get("topic") or ""),
            "python_version": str(pep.get("python_version") or ""),
            "created": str(pep.get("created") or ""),
            "reading_level": reading_level({"number": number, **pep}),
            "url": pep_url(number),
        }
        rows.append(row)

    with INDEX_CSV.open("w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)

    status_counter = Counter(row["status"] for row in rows)
    type_counter = Counter(row["type"] for row in rows)
    topic_counter = Counter(row["topic"] or "none" for row in rows)
    level_counter = Counter(row["reading_level"] for row in rows)

    summary = [
        "# PEP 索引摘要",
        "",
        f"来源：{API_URL}",
        f"总数：{len(rows)}",
        "",
        "## 按状态统计",
        "",
    ]
    summary.extend(f"- {key}: {status_counter[key]}" for key in sorted(status_counter))
    summary.extend(["", "## 按类型统计", ""])
    summary.extend(f"- {key}: {type_counter[key]}" for key in sorted(type_counter))
    summary.extend(["", "## 按主题统计", ""])
    summary.extend(f"- {key}: {topic_counter[key]}" for key in sorted(topic_counter))
    summary.extend(["", "## 建议阅读层级统计", ""])
    summary.extend(f"- {key}: {level_counter[key]}" for key in sorted(level_counter))
    summary.extend(["", "## 后续动作", ""])
    summary.extend([
        "- 用 `peps-index.csv` 追踪每篇 PEP 的阅读状态。",
        "- `reading_level` 是初始建议，可以在学习过程中调整。",
        "- 公众号文章和书稿章节应引用官方 PEP 页面，而不是复制全文。",
    ])

    SUMMARY_MD.write_text("\n".join(summary) + "\n", encoding="utf-8")

    print(f"wrote {INDEX_CSV}")
    print(f"wrote {SUMMARY_MD}")
    print(f"total {len(rows)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

