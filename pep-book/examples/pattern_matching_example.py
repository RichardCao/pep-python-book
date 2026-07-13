import sys


EXAMPLE = r'''
from dataclasses import dataclass


@dataclass
class Click:
    x: int
    y: int


@dataclass
class KeyPress:
    key: str


@dataclass
class Point:
    x: int
    y: int


def describe_event(event: object) -> str:
    match event:
        case {"type": "click", "x": x, "y": y}:
            return f"mapping click at ({x}, {y})"
        case ["move", x, y]:
            return f"sequence move to ({x}, {y})"
        case Click(x=0, y=0):
            return "origin click"
        case Click(x=x, y=y) if x == y:
            return f"diagonal click at {x}"
        case KeyPress(key="q"):
            return "quit"
        case Point(x=x, y=y):
            return f"point at ({x}, {y})"
        case _:
            return "unknown event"


events = [
    {"type": "click", "x": 12, "y": 8},
    ["move", 3, 4],
    Click(0, 0),
    Click(5, 5),
    KeyPress("q"),
    Point(2, 9),
    object(),
]
for event in events:
    print(describe_event(event))
'''


def main() -> None:
    if sys.version_info < (3, 10):
        print("PEP 634 structural pattern matching requires Python 3.10 or newer.")
        print("Run this example with python3.10+ to execute the match statement.")
        return

    exec(EXAMPLE, {})


if __name__ == "__main__":
    main()
