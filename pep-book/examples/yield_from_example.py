from __future__ import annotations

from typing import Generator


def section(name: str, items: list[str]) -> Generator[str, None, int]:
    yield f"[{name}]"
    for item in items:
        yield f"- {item}"
    return len(items)


def outline() -> Generator[str, None, int]:
    count = 0
    count += yield from section("PEP 255", ["yield", "generator iterator"])
    count += yield from section("PEP 342", ["send", "throw", "close"])
    return count


def main() -> None:
    gen = outline()
    try:
        while True:
            print(next(gen))
    except StopIteration as exc:
        print(f"items={exc.value}")


if __name__ == "__main__":
    main()

