from __future__ import annotations

from functools import wraps
from typing import Callable, TypeVar


F = TypeVar("F", bound=Callable[..., object])


def trace(func: F) -> F:
    @wraps(func)
    def wrapper(*args: object, **kwargs: object) -> object:
        print(f"call {func.__name__}")
        return func(*args, **kwargs)

    return wrapper  # type: ignore[return-value]


def label(name: str) -> Callable[[F], F]:
    def decorate(func: F) -> F:
        setattr(func, "label", name)
        return func

    return decorate


@trace
@label("PEP 318")
def render_title(number: int) -> str:
    return f"PEP {number}"


def main() -> None:
    print(getattr(render_title, "label", "<missing>"))
    print(render_title(318))


if __name__ == "__main__":
    main()

