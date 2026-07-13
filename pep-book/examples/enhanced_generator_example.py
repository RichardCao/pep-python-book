from __future__ import annotations

from typing import Generator


def running_total() -> Generator[int, int, None]:
    total = 0
    while True:
        value = yield total
        total += value


def main() -> None:
    counter = running_total()
    print(next(counter))
    print(counter.send(5))
    print(counter.send(7))
    counter.close()


if __name__ == "__main__":
    main()

