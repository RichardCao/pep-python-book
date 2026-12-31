"""Probe selected counterexamples in the v0.2 chapter review on CPython 3.11."""

import ast
import importlib
import io
import logging
from pathlib import Path
import re
import sys
from string import Template
import runpy

from packaging.version import Version


BOOK = Path(__file__).resolve().parents[3] / "final/book/chapters"


def snippet(chapter, index):
    path = next(BOOK.glob(f"{chapter:02}-*.md"))
    return re.findall(r"^```python\n(.*?)\n```$", path.read_text(), re.M | re.S)[index - 1]


def example(chapter, index, **bindings):
    exec(snippet(chapter, index), bindings)
    return bindings


def syntax_error(source):
    try:
        compile(source, "<chapter>", "exec")
    except SyntaxError as error:
        return error.msg
    raise AssertionError("expected SyntaxError")


def first_part():
    namespace = {}
    exec('def late():\n    value = 1\n    "text"', namespace)
    assert namespace["late"].__doc__ is None
    print("C05", namespace["late"].__doc__, "²".isdigit(), "²".isdecimal())
    channel = example(8, 4)["channel"]
    stream = channel()
    try:
        stream.send(3)
    except TypeError:
        stream.close()
    else:
        raise AssertionError("unexpected send")
    assert stream.gi_frame is None
    print("C08 closed before first yield")


class TraceIterator:
    def __init__(self):
        self.calls = []

    def __iter__(self):
        return self

    def __next__(self):
        self.calls.append("next")
        return 1

    def send(self, value):
        self.calls.append("send")
        return value

    def throw(self, *args):
        self.calls.append("throw")
        return 2

    def close(self):
        self.calls.append("close")


def delegation():
    forward = example(10, 5)["forward"]
    child = TraceIterator()
    reader = forward(child, True)
    next(reader)
    reader.send(None)
    reader.send(7)
    reader.throw(ValueError())
    try:
        reader.throw(GeneratorExit())
    except GeneratorExit:
        pass
    else:
        raise AssertionError("exit swallowed")
    plain = forward(iter([1, 2]), True)
    assert next(plain) == 1
    try:
        plain.send(7)
    except AttributeError as error:
        assert error.name == "send"
        print("C10", error)
    else:
        raise AssertionError("sent to list iterator")
    assert child.calls == ["next", "next", "send", "throw", "close"]
    print("C10", child.calls)


def expressions():
    for index in (2, 3):
        scope = {"func": "old"}
        seen = []
        scope["g"] = scope["f"] = lambda wrapped: seen.append(scope["func"] == "old") or wrapped
        exec(snippet(11, index), scope)
        print("C11", index, "sees old binding", seen)
        assert seen == [index == 2] * 2

    class Payload:
        def __str__(self):
            calls.append("format")
            return "data"

    def expensive():
        calls.append("compute")
        return Payload()

    routes = snippet(12, 4).split("\n\n")
    assert len(routes) == 3
    for level in (logging.WARNING, logging.DEBUG):
        logger = logging.Logger("probe", level=level)
        output = io.StringIO()
        logger.addHandler(logging.StreamHandler(output))
        for index, route in enumerate(routes):
            calls = []
            exec(route, dict(logger=logger, expensive=expensive, logging=logging))
            expected = ["compute", "format"]
            if level == logging.WARNING:
                expected = [expected, ["compute"], []][index]
            assert calls == expected
            print("C12", level, index, calls)
        assert output.getvalue() == "payload=data\n" * (3 if level == logging.DEBUG else 0)

    class Pattern:
        count = 0

        def search(self, data):
            self.count += 1
            return re.search("(a)", data)

    for index in (2, 3):
        pattern = Pattern()
        scope = {"pattern": pattern}
        for data, result, count in (("a", "a", 2 if index == 2 else 1), ("b", None, 1)):
            scope["data"] = data
            pattern.count = 0
            exec(snippet(13, index), scope)
            assert scope["group"] == result and pattern.count == count
            print("C13", index, data, result, count)
        for initial in ({}, {"group": "old"}):
            assert example(13, index, pattern=pattern, data="b", **initial)["group"] is None
    broken = snippet(13, 3).split("\nelse:")[0]
    exec(broken, scope := dict(pattern=pattern, data="b", group="old"))
    assert scope["group"] == "old"
    print("C13 removed else:", scope["group"])
    example(26, 4)
    assert example(15, 1)["echo"](0) == 0
    print("C15 echo(0) = 0")


def exceptions_and_imports():
    try:
        raise ExceptionGroup("test", [ValueError()])
    except* ValueError:
        for number in range(2):
            if not number:
                continue
            break
    assert number == 1
    for jump in ("return", "continue", "break"):
        body = f"def test():\n    while True:\n        try: pass\n        except* ValueError: {jump}"
        assert "except*" in syntax_error(body)
        print("C16", jump, "SyntaxError")
    outer = "while True:\n    try:\n        pass\n    except* ValueError:\n        break"
    print("C16 inner loop accepted; outer:", syntax_error(outer))
    hooks = runpy.run_path(str(BOOK.parents[2] / "examples/import_hook_example.py"))
    name = hooks["MODULE_NAME"]
    queries = []

    class CountingFinder(hooks["MemoryFinder"]):
        def find_spec(self, fullname, path, target=None):
            if fullname == name:
                queries.append(fullname)
            return super().find_spec(fullname, path, target)

    finder = CountingFinder()
    assert name not in sys.modules
    sys.meta_path.insert(0, finder)
    try:
        module = importlib.import_module(name)
        assert module.ORIGIN == "memory" and len(queries) == 1
        assert importlib.import_module(name) is module and len(queries) == 1
        sys.modules[name] = None
        try:
            importlib.import_module(name)
        except ModuleNotFoundError:
            assert len(queries) == 1
        else:
            raise AssertionError("import should fail")
        del sys.modules[name]
        assert importlib.import_module(name) is not module and len(queries) == 2
        print("C17/C18 memory: 1 1 1 (blocked) 2")
    finally:
        sys.meta_path.remove(finder)
        sys.modules.pop(name, None)
    assert "sys" in sys.builtin_module_names
    print("C18", sys.__spec__.origin, sys.__spec__.has_location)


def types_and_factories():
    source = snippet(27, 1)
    default = ast.parse(source).body[0]
    enabled = ast.parse(source, type_comments=True).body[0]
    assert default.type_comment is None and enabled.type_comment == "List[int]"
    annotated = ast.parse(snippet(27, 2)).body[0]
    assert isinstance(annotated, ast.AnnAssign)
    print("C27", default.type_comment, enabled.type_comment, type(annotated).__name__)

    class Coordinate(int):
        pass

    scope = example(30, 4)
    exec(snippet(30, 5), scope)
    for field in ({}, {"y": 0}, {"y": False}, {"y": Coordinate(1)}):
        try:
            result = scope["parse_click"]({"type": "click", "x": 2, **field})
        except ValueError as error:
            assert type(field.get("y")) is not int and str(error) == "bad coordinates"
            print("C30", type(field.get("y")), error)
        else:
            assert type(field["y"]) is int and result["y"] == 0
            print("C30", result)
    scope = {}
    for index in range(1, 6):
        exec(snippet(32, index), scope)
    print("C32", scope["Concatenate"])

    scope = example(34, 2)
    for index in (3, 4):
        exec(snippet(34, index), scope)
    item = scope["circle"]
    assert type(item) is scope["Circle"] and item.scale == 2.0 and item.radius == 4.0
    print("C34", type(item).__name__, item.scale, item.radius)
    wrong = example(34, 5)
    assert type(wrong["item"]) is wrong["Shape"]


def versions_and_history():
    for raw, expected in (
        ("1.0.0-alpha", ("1.0.0a0", "1.0.0a0", None)),
        ("1.0.0+build", ("1.0.0+build", "1.0.0", "build")),
    ):
        version = Version(raw)
        assert (str(version), version.public, version.local) == expected
        print("C38", raw, *expected)
    candidates = example(38, 2)
    matching = candidates["spec"].filter
    assert list(matching(candidates["versions"], prereleases=False)) == ["1.2", "1.8"]
    assert list(matching(candidates["versions"], prereleases=True)) == ["1.2", "1.8", "1.9rc1"]
    message = example(48, 1)["message"]
    assert isinstance(message, Template)
    try:
        message.substitute(name="Ada")
    except KeyError as error:
        print("C48", error, message.safe_substitute(name="Ada"))
    else:
        raise AssertionError("missing argument accepted")
    try:
        [1, 2] @ ["a", "b"]
    except TypeError as error:
        print("C50", error)
    else:
        raise AssertionError("unexpected list product")

if __name__ == "__main__":
    first_part()
    delegation()
    expressions()
    exceptions_and_imports()
    types_and_factories()
    versions_and_history()
