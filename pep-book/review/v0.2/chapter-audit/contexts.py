"""Check the Python fragments that need a surrounding statement or function."""

import asyncio
from contextlib import asynccontextmanager
from contextvars import ContextVar
import importlib.util
import re
from textwrap import indent
from types import SimpleNamespace

from counterexamples import example, snippet, syntax_error


def hosted(chapter, index, signature, **scope):
    source = snippet(chapter, index)
    syntax_error(source)
    definition = signature + ":\n" + indent(source, "    ")
    exec(definition, scope)
    print(f"C{chapter:02}-{index}", signature)
    return scope["probe"]


def sync_fragments():
    values = [1, 2]
    delegate = hosted(10, 1, "def probe(EXPR)")
    loop = hosted(10, 6, "def probe(child)")
    assert list(delegate(values)) == list(loop(lambda: values)) == values
    search = hosted(13, 6, "def probe(pattern, data)")
    assert search(re.compile("(a)"), "a") == "a"
    assert search(re.compile("(a)"), "b") is None
    finder = hosted(17, 4, "def probe(fullname, loader)", importlib=importlib)
    assert finder("virtual_module", None).name == "virtual_module"


def matches():
    for index, argument, sample, expected in (
        (5, "value", None, "anything"),
        (8, "command", "quit", "bye"),
        (10, "items", [1, 2, 3], (1, [2, 3])),
        (11, "event", {"name": "Ada", "age": 18}, ("Ada", 18)),
    ):
        check = hosted(15, index, f"def probe({argument})")
        assert check(sample) == expected

    source = snippet(15, 12)
    syntax_error(source)
    declaration, body = source.split("match point:")
    scope = {}
    exec(declaration + "def probe(point):\n    match point:\n" + indent(body, "    "), scope)
    point = scope["Point"]
    print("C15-12 Point + def probe(point)")
    assert scope["probe"](point(2, 3)) == 5
    diagonal = hosted(15, 14, "def probe(point)", Point=point)
    assert diagonal(point(2, 2)) == "diagonal" and diagonal(point(1, 2)) is None

    scope["Color"] = SimpleNamespace(RED="red")
    for index, hit, miss in ((9, "red", "blue"), (13, point(2, 3), None)):
        source = snippet(15, index)
        syntax_error(source)
        body = source.replace("...", "return True")
        exec("def probe(value):\n    match value:\n" + indent(body, "        "), scope)
        print(f"C15-{index}", "case inside match, ellipsis instrumented")
        assert scope["probe"](hit) is True and scope["probe"](miss) is None


async def async_fragments():
    events = []

    @asynccontextmanager
    async def resource():
        events.append("enter")
        yield
        events.append("exit")

    async def cleanup():
        events.append("release")

    fetch = example(22, 1)["fetch"]
    await hosted(22, 2, "async def probe(fetch)")(fetch)
    await hosted(22, 4, "async def probe(resource)")(resource())
    assert events == ["enter", "exit"]
    ticker = example(23, 2)["ticker"]
    for chapter, index, name in ((22, 5, "stream"), (23, 4, "agen")):
        stream = ticker(3)
        await hosted(chapter, index, f"async def probe({name})")(stream)
        assert await anext(stream, "finished") == "finished"
    generator = hosted(23, 6, "async def probe(item, cleanup)")(7, cleanup)
    assert await anext(generator) == 7
    await generator.aclose()
    assert events[-1] == "release"

    request = ContextVar("request", default="before")
    middleware = hosted(24, 6, "async def probe(request_id, current_id, app)")

    async def fail():
        assert request.get() == "during"
        raise ValueError("test")

    try:
        await middleware(request, "during", fail)
    except ValueError:
        assert request.get() == "before"
    else:
        raise AssertionError("exception swallowed")


if __name__ == "__main__":
    sync_fragments()
    matches()
    asyncio.run(async_fragments())
