"""Inspect PEP 735 dependency groups and selected PEP 751 fields."""

from __future__ import annotations

import tomllib
from typing import Any


PYPROJECT = b"""
[dependency-groups]
test = ["pytest", "coverage"]
typing = ["mypy", "types-requests"]
typing-test = [
  { include-group = "typing" },
  { include-group = "test" },
  "useful-types",
]
"""

PYLOCK_EXCERPT = b"""
lock-version = "1.0"
requires-python = ">=3.12"
dependency-groups = ["typing-test"]
created-by = "pep-book-example"

[[packages]]
name = "pytest"
version = "8.3.0"
"""


def expand_group(groups: dict[str, list[Any]], name: str, stack: tuple[str, ...] = ()) -> list[str]:
    if name in stack:
        raise ValueError(f"cyclic include: {' -> '.join((*stack, name))}")
    items: list[str] = []
    for item in groups[name]:
        if isinstance(item, str):
            items.append(item)
        elif isinstance(item, dict) and set(item) == {"include-group"}:
            items.extend(expand_group(groups, item["include-group"], (*stack, name)))
        else:
            raise TypeError(f"unsupported dependency group item: {item!r}")
    return items


def main() -> None:
    pyproject = tomllib.loads(PYPROJECT.decode("utf-8"))
    groups = pyproject["dependency-groups"]

    print("expanded typing-test:")
    for dependency in expand_group(groups, "typing-test"):
        print(f"  {dependency}")

    try:
        expand_group({"loop": [{"include-group": "loop"}]}, "loop")
    except ValueError as error:
        print(error)
    else:
        raise AssertionError("cycle accepted")

    print("field excerpt only")
    lock = tomllib.loads(PYLOCK_EXCERPT.decode("utf-8"))
    print(f"lock-version: {lock['lock-version']}")
    print(f"lock dependency groups: {', '.join(lock['dependency-groups'])}")
    print(f"locked package: {lock['packages'][0]['name']}=={lock['packages'][0]['version']}")


if __name__ == "__main__":
    main()

