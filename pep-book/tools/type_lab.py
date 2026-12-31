"""Check the positive and negative calls from chapters 26–35 with mypy."""

from pathlib import Path
import subprocess
import sys
import tempfile


CASES = {
    26: ("""from typing import Any
def double(count: int) -> int:
    return count * 2

external: Any = "3"
double(external)
""", "double(3)", 'double("3")', "arg-type"),
    27: ("count: int\n", "count = 3", 'count = "3"', "assignment"),
    28: ("""from typing import Protocol, runtime_checkable
@runtime_checkable
class Resource(Protocol):
    def close(self) -> None: ...
class File:
    def close(self) -> None: pass
class Default:
    def close(self, force: bool = False) -> None: pass
class Wrong:
    def close(self, force: bool) -> None: pass
def release(item: Resource) -> None:
    item.close()
release(Default())
""", "release(File())", "release(Wrong())", "arg-type"),
    29: ("", 'names: list[str] = ["Ada"]', "names: list[str] = [3]", "list-item"),
    30: ("""from typing import TypedDict
class Click(TypedDict):
    type: str
    x: int
    y: int
""", 'event: Click = {"type":"click", "x":2, "y":3}',
         'event: Click = {"type":"click", "x":2}', "typeddict-item"),
    31: ("", 'event: int | str = "ok"', "event: int | str = None", "assignment"),
    32: ("""from typing import Callable, ParamSpec
from functools import wraps
Params = ParamSpec("Params")
def format_pep(number: int, title: str) -> str:
    return f"PEP {number}: {title}"
def trace(func: Callable[Params, str]) -> Callable[Params, str]:
    @wraps(func)
    def call(*args: Params.args, **kwargs: Params.kwargs) -> str:
        return func(*args, **kwargs)
    return call
def loose(func: Callable[..., str]) -> Callable[..., str]:
    return trace(func)
loose(format_pep)("ParamSpec", 612)
""", 'trace(format_pep)(612, "ParamSpec")', 'trace(format_pep)("ParamSpec", 612)', "arg-type"),
    33: ("""from typing import Generic, TypeVarTuple
Shape = TypeVarTuple("Shape")
class Height: pass
class Width: pass
class Batch: pass
class Array(Generic[*Shape]): pass
def batch(image: Array[*Shape]) -> Array[Batch, *Shape]:
    return Array()
def draw(image: Array[Height, Width]) -> None: pass
photo = Array[Height, Width]()
stack = batch(photo)
""", "draw(photo)", "draw(stack)", "arg-type"),
    34: ("""from typing import Self
class Shape:
    @classmethod
    def make(cls) -> Self:
""", "        return cls()", "        return Shape()", "return-value"),
    35: ("""def first[Item](items: list[Item]) -> Item:
    return items[0]
""", "number: int = first([3])", 'number: int = first(["3"])', "assignment"),
}


def check(folder, chapter, setup, line, expected, *, name=None, inferred=None):
    variant = name or ("ok" if expected is None else "swap" if "Width, Height" in line else "error")
    path = folder / f"chapter{chapter}_{variant}.py"
    path.write_text(setup + line + "\n")
    target = "3.12" if chapter == 35 else "3.11"
    result = subprocess.run(
        [sys.executable, "-m", "mypy", "--python-version", target, "--show-error-codes", path],
        cwd=folder, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=90,
    )
    print(chapter, target, line, result.stdout.strip())
    if expected is None:
        result.check_returncode()
        if inferred:
            assert f'{path.name}:{len(setup.splitlines()) + 1}: note: Revealed type is "{inferred}"' in result.stdout
        return
    errors = [item for item in result.stdout.splitlines() if ": error:" in item]
    location = f"{path.name}:{len(setup.splitlines()) + 1}:"
    if result.returncode != 1 or not errors or not all(
        location in item and f"[{expected}]" in item for item in errors
    ):
        raise AssertionError(f"expected {expected} at {location}")


def fields(folder):
    header = "def receive(raw: object) -> int:\n    if not isinstance(raw, dict):\n        raise ValueError\n"
    check(folder, 26, header, '    reveal_type(raw["x"])\n    return raw["x"] * 2', None,
          name="bare", inferred="Any")
    header += '    value: object = raw["x"]\n'
    check(folder, 26, header, "    return value * 2", "operator", name="unchecked")
    check(folder, 26, header + "    if not isinstance(value, int):\n        raise ValueError\n",
          "    return value * 2", None, name="narrowed")


def readonly(folder):
    header = """from typing import TypedDict
from typing_extensions import ReadOnly
class Author(TypedDict):
    name: str
author: Author = {"name": "Ada"}
class Label(TypedDict):
    name: """
    for kind, code in (("ReadOnly[object]", None), ("object", "assignment")):
        check(folder, 30, header + kind + "\n", "label: Label = author", code,
              name="mutable" if code else "readonly")


def parameters(folder):
    header = """from typing import Callable, Concatenate, ParamSpec
Params = ParamSpec("Params")
def attach(callback: Callable[Concatenate[int, Params], str]) -> Callable[Concatenate[int, Params], str]:
    return callback
def read(number: int) -> str:
    return str(number)
"""
    check(folder, 32, header, "attach(read)(1)", None, name="positional")
    check(folder, 32, header, "attach(read)(number=1)", "call-arg", name="keyword")
    header = """class MyStr(str):
    pass
def bounded[Item: str](value: Item) -> Item:
    return value
def constrained[Item: (str, bytes)](value: Item) -> Item:
    return value
"""
    for func, inferred in (("bounded", "chapter35_bounded.MyStr"), ("constrained", "str")):
        check(folder, 35, header, f'reveal_type({func}(MyStr("a")))', None, name=func, inferred=inferred)


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as directory:
        fields(Path(directory))
        readonly(Path(directory))
        parameters(Path(directory))
        for number, (source, positive, negative, code) in CASES.items():
            check(Path(directory), number, source, positive, None)
            check(Path(directory), number, source, negative, code)
            if number == 33:
                check(Path(directory), number, source, "draw(Array[Width, Height]())", code)
