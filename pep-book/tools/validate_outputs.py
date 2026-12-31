#!/usr/bin/env python3
"""Validate PEP article/book outputs before batch production."""

from __future__ import annotations

import argparse
import csv
import re
import shlex
import subprocess
import sys
import tomllib
from dataclasses import dataclass
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
DEFAULT_PYTHON = ROOT / ".venv-3.11" / "bin" / "python"

AI_HOTSPOTS = (
    "一方面",
    "另一方面",
    "既要",
    "也要",
    "优点",
    "缺点",
)

DATE_RE = re.compile(r"截至\s+(\d{4}-\d{2}-\d{2})")
CMD_RE = re.compile(r"(?m)^\s*(\.venv-3\.11/bin/python\s+[^\n]+)$")


@dataclass
class Issue:
    severity: str
    path: Path
    message: str


def rel(path: Path) -> str:
    try:
        return str(path.relative_to(ROOT))
    except ValueError:
        return str(path)


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def add(issues: list[Issue], severity: str, path: Path, message: str) -> None:
    issues.append(Issue(severity, path, message))


def has_markdown_heading(text: str) -> bool:
    block = re.search(r"(?m)^# /// script\n((?:#(?: .*)?\n)+?)# ///$", text)
    if block:
        try:
            metadata = tomllib.loads("\n".join(line[2:] for line in block[1].splitlines()))
        except tomllib.TOMLDecodeError:
            return True
        if metadata and metadata.keys() <= {"dependencies", "requires-python", "tool"}:
            text = text[:block.start()] + text[block.end():]
    return any(line.startswith("#") for line in text.splitlines())


def validate_wechat_txt(path: Path, issues: list[Issue]) -> None:
    text = read_text(path)
    lines = text.splitlines()
    if not lines:
        add(issues, "error", path, "empty article")
        return
    if len(lines[0]) > 60:
        add(issues, "error", path, f"summary line exceeds 60 chars: {len(lines[0])}")
    if len(lines) < 2 or not lines[1].startswith("作者按："):
        add(issues, "error", path, "line 2 must start with 作者按：")
    if any(not line.strip() for line in lines):
        add(issues, "error", path, "wechat txt must not contain blank lines")
    if has_markdown_heading(text):
        add(issues, "error", path, "wechat txt must not contain Markdown headings")
    if "```" in text:
        add(issues, "error", path, "wechat txt must not contain fenced code blocks")
    if "python3 pep-book/examples" in text:
        add(issues, "error", path, "old example command remains: python3 pep-book/examples")
    for token in AI_HOTSPOTS:
        if token in text:
            add(issues, "warn", path, f"AI-style hotspot token present: {token}")


def validate_wechat_markdown(path: Path, issues: list[Issue], strict_final: bool) -> None:
    text = read_text(path)
    if strict_final:
        add(issues, "error", path, "final wechat output must be .txt, not .md")
    else:
        add(issues, "warn", path, "wechat output is .md; final output should be .txt")
    if "python3 pep-book/examples" in text:
        add(issues, "error", path, "old example command remains: python3 pep-book/examples")


def validate_book(path: Path, issues: list[Issue], strict_final: bool) -> None:
    text = read_text(path)
    if "python3 pep-book/examples" in text:
        add(issues, "error", path, "old example command remains: python3 pep-book/examples")
    if strict_final:
        if not re.search(r"^## 练习：.+\n\n.+\n\n对照答案：\S.+", text, re.M):
            add(issues, "error", path, "missing task or feedback")
        if text.count("```") % 2:
            add(issues, "error", path, "unclosed code fence")
        for filename in re.findall(r"pep-book/examples/[a-zA-Z0-9_./-]+\.py\b", text):
            if not (ROOT / filename).is_file():
                add(issues, "error", path, f"missing example: {filename}")
        if not re.search(r"^## 参考资料\n\n- .*https://", text, re.M):
            add(issues, "error", path, "book chapter missing 参考资料")
    for token in AI_HOTSPOTS:
        if token in text:
            add(issues, "warn", path, f"AI-style hotspot token present: {token}")


def validate_dates(path: Path, issues: list[Issue], review_date: str | None) -> None:
    text = read_text(path)
    for match in DATE_RE.finditer(text):
        date = match.group(1)
        if review_date and date != review_date:
            add(issues, "warn", path, f"date {date} differs from review date {review_date}")
        if not any(marker in text for marker in ("docs.python.org", "peps.python.org", "packaging.python.org", "typing.python.org")):
            add(issues, "warn", path, f"date {date} appears without official source link")


def collect_example_commands(paths: list[Path]) -> list[tuple[Path, str]]:
    commands: list[tuple[Path, str]] = []
    for path in paths:
        text = read_text(path)
        for match in CMD_RE.finditer(text):
            cmd = match.group(1).strip()
            if " pep-book/examples/" in cmd or cmd.endswith(" -V"):
                commands.append((path, cmd))
    return commands


def run_example_commands(commands: list[tuple[Path, str]], issues: list[Issue]) -> None:
    seen: set[str] = set()
    for path, cmd in commands:
        if cmd in seen:
            continue
        seen.add(cmd)
        try:
            result = subprocess.run(
                shlex.split(cmd), cwd=ROOT, text=True, capture_output=True, timeout=20,
            )
        except (subprocess.TimeoutExpired, OSError) as error:
            add(issues, "error", path, f"cannot run {cmd}: {error}")
            continue
        if result.returncode != 0:
            add(
                issues,
                "error",
                path,
                f"example command failed ({cmd}): {result.stderr.strip() or result.stdout.strip()}",
            )


def sample_paths() -> tuple[list[Path], list[Path]]:
    sample_dir = ROOT / "pep-book" / "revised" / "samples"
    wechat = sorted(sample_dir.glob("0*-wechat-narrative-sample.txt"))
    book = sorted(sample_dir.glob("*-book-narrative-sample.md"))
    return wechat, book


def revised_paths() -> tuple[list[Path], list[Path]]:
    wechat_dir = ROOT / "pep-book" / "revised" / "articles" / "wechat"
    book_dir = ROOT / "pep-book" / "revised" / "book" / "chapters"
    wechat = sorted([*wechat_dir.glob("*.txt"), *wechat_dir.glob("*.md")])
    book = sorted(book_dir.glob("*.md"))
    return wechat, book


def final_paths() -> tuple[list[Path], list[Path]]:
    wechat_dir = ROOT / "pep-book" / "final" / "articles" / "wechat"
    book_dir = ROOT / "pep-book" / "final" / "book" / "chapters"
    wechat = sorted([*wechat_dir.glob("*.txt"), *wechat_dir.glob("*.md")])
    book = sorted(book_dir.glob("*.md"))
    return wechat, book


def validate_manifest(issues: list[Issue]) -> None:
    path = ROOT / "pep-book" / "revised" / "revision" / "batch-generation-manifest.csv"
    if not path.exists():
        add(issues, "error", path, "manifest missing")
        return
    with path.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    if len(rows) != 50:
        add(issues, "error", path, f"manifest should contain 50 rows, found {len(rows)}")
    units = [row.get("unit", "") for row in rows]
    if len(set(units)) != len(units):
        add(issues, "error", path, "manifest contains duplicate unit ids")
    for row in rows:
        unit_path = Path(row.get("wechat_output", ""))
        book_path = Path(row.get("book_output", ""))
        if unit_path and not (ROOT / unit_path).exists():
            add(issues, "warn", path, f"missing wechat output for unit {row.get('unit')}: {unit_path}")
        if book_path and not (ROOT / book_path).exists():
            add(issues, "warn", path, f"missing book output for unit {row.get('unit')}: {book_path}")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--scope", choices=("samples", "revised", "final", "both"), default="samples")
    parser.add_argument("--strict-final", action="store_true")
    parser.add_argument("--run-examples", action="store_true")
    parser.add_argument("--review-date", default=None)
    args = parser.parse_args()

    issues: list[Issue] = []
    path_sets: list[tuple[list[Path], list[Path]]] = []
    if args.scope in ("samples", "both"):
        path_sets.append(sample_paths())
    if args.scope in ("revised", "both"):
        path_sets.append(revised_paths())
    if args.scope == "final":
        path_sets.append(final_paths())

    all_paths: list[Path] = []
    for wechat_paths, book_paths in path_sets:
        all_paths.extend(wechat_paths)
        all_paths.extend(book_paths)
        for path in wechat_paths:
            if path.suffix == ".txt":
                validate_wechat_txt(path, issues)
            else:
                validate_wechat_markdown(path, issues, args.strict_final)
            validate_dates(path, issues, args.review_date)
        for path in book_paths:
            validate_book(path, issues, args.strict_final and args.scope == "final")
            validate_dates(path, issues, args.review_date)

    if args.scope == "final":
        for directory, files in [("book", book_paths), ("wechat", wechat_paths)]:
            numbers = [int(path.name.split("-")[0]) for path in files if path.name.split("-")[0].isdigit()]
            if len(files) != 50 or numbers != list(range(1, 51)):
                add(issues, "error", ROOT / "pep-book/final" / directory, "expected exactly units 1–50")
        referenced = {
            filename for path in book_paths
            for filename in re.findall(r"^\.venv-3\.11/bin/python (pep-book/examples/[\w./-]+\.py)$",
                                       read_text(path), re.M)
        }
        for script in (ROOT / "pep-book/examples").glob("*.py"):
            if rel(script) not in referenced:
                add(issues, "error", script, "missing example command in chapters")
    elif args.scope in ('revised', 'both'):
        validate_manifest(issues)

    if args.run_examples:
        if not DEFAULT_PYTHON.exists():
            add(issues, "error", DEFAULT_PYTHON, "missing .venv-3.11 python")
        else:
            run_example_commands(collect_example_commands(all_paths), issues)

    errors = [issue for issue in issues if issue.severity == "error"]
    warnings = [issue for issue in issues if issue.severity == "warn"]

    for issue in issues:
        print(f"{issue.severity.upper()}: {rel(issue.path)}: {issue.message}")

    print(f"Checked files: {len(all_paths)}")
    print(f"Errors: {len(errors)}")
    print(f"Warnings: {len(warnings)}")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
