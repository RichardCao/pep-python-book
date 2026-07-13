from __future__ import annotations

import re


PATTERN = re.compile(r"PEP (?P<number>\d+): (?P<title>.+)")


def parse_titles(lines: list[str]) -> list[str]:
    return [
        f"{match.group('number')} -> {match.group('title')}"
        for line in lines
        if (match := PATTERN.search(line)) is not None
    ]


def main() -> None:
    lines = [
        "PEP 572: Assignment Expressions",
        "not a PEP line",
        "PEP 570: Python Positional-Only Parameters",
    ]
    print("\n".join(parse_titles(lines)))


if __name__ == "__main__":
    main()

