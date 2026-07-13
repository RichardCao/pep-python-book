"""Demonstrate PEP 695 syntax without breaking Python 3.11 runs."""

from __future__ import annotations

import sys


PEP_695_SOURCE = """
def first[T](items: list[T]) -> T:
    return items[0]


class Box[T]:
    def __init__(self, value: T) -> None:
        self.value = value


type Response[T] = dict[str, T] | list[T]
"""


def main() -> None:
    print(f"running on Python {sys.version_info.major}.{sys.version_info.minor}")
    print("PEP 695 source:")
    print(PEP_695_SOURCE.strip())

    if sys.version_info < (3, 12):
        print("skip compile: PEP 695 syntax requires Python 3.12+")
        return

    compile(PEP_695_SOURCE, "<pep-695-demo>", "exec")
    print("compile ok")


if __name__ == "__main__":
    main()

