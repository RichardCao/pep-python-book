from typing import Callable, Optional, Sequence, TypeVar


T = TypeVar("T")


def first(items: Sequence[T]) -> T:
    return items[0]


def find_even(items: Sequence[int]) -> Optional[int]:
    for item in items:
        if item % 2 == 0:
            return item
    return None


def run(callback: Callable[[int], str]) -> str:
    return callback(484)


def main() -> None:
    print(first(["typing", "pep"]))
    print(find_even([1, 3, 6]))
    print(run(lambda number: f"PEP {number}"))
    print(first.__annotations__)


if __name__ == "__main__":
    main()

