from functools import wraps
from typing import Callable, ParamSpec, TypeVar


P = ParamSpec("P")
R = TypeVar("R")


def trace(func: Callable[P, R]) -> Callable[P, R]:
    @wraps(func)
    def inner(*args: P.args, **kwargs: P.kwargs) -> R:
        print("call", func.__name__)
        return func(*args, **kwargs)

    return inner


@trace
def format_pep(number: int, title: str) -> str:
    return f"PEP {number}: {title}"


def main() -> None:
    print(format_pep(612, "ParamSpec"))
    print(format_pep.__name__)
    print(trace.__annotations__)


if __name__ == "__main__":
    main()

