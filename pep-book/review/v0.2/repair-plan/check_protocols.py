"""Run the G1 tests for warnings, generators, with and delegation on CPython 3.11."""

import asyncio
from contextlib import redirect_stdout
import inspect
import io
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from textwrap import indent
from types import SimpleNamespace
import warnings

from check_articles import article, ARTICLES


PLAN = Path(__file__).resolve().parent
sys.path.insert(0, str(PLAN.parent / "chapter-audit"))
from counterexamples import example, snippet


def body(number, start, end, signature):
    lines = next(ARTICLES.glob(f"{number:03}-*.txt")).read_text().splitlines()
    code = indent("\n".join(lines[start-1:end]), "    ")
    scope = {}
    exec(compile(f"{signature}:\n{code}", f"W{number:03}:{start}", "exec"), scope)
    return scope["probe"]


def check_warnings():
    read = article(6, (19, 20))["read_config"]
    assert inspect.signature(read).parameters["strict"].kind == inspect.Parameter.KEYWORD_ONLY
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        example(6, 1)
        assert str(caught[-1].message) == "deprecated"
        for span in ((57, 57), (60, 64)):
            body(6, *span, "def probe(warnings)")(warnings)
        assert caught[-1].filename == __file__ and caught[-2].filename == "W006:57"
        assert example(6, 2)["old_reader"]() == "old format"
        assert caught[-1].filename == __file__
        export = example(6, 3)["export"]
        assert caught[-1].lineno == len(snippet(6, 3).splitlines())
        assert export(charset=None) == "utf-8" and export(encoding="ascii") == "ascii"
        try:
            export(encoding="utf-8", charset="ascii")
        except TypeError as error:
            assert str(error) == "choose one spelling"
        else:
            raise AssertionError("accepted both spellings")
        print("C06 warning lines", [warning.lineno for warning in caught], "conflict TypeError")


def check_iteration():
    assert list(article(7, (4, 7))["numbers"]()) == [1, 2, 3]
    producer = article(7, (24, 26), (28, 31), source=[1, 2])
    producer["producer"](producer["callback"])
    assert producer["seen"] == [1, 2]
    article(7, (34, 35), producer=lambda: iter([1, 2]))
    tokens = iter(["target", "later"])
    article(7, (39, 41), (45, 47), source=tokens, tokenize_all=lambda source: [], tokenize=iter)
    assert next(tokens) == "later"
    counter = article(7, (51, 58))["Counter"]()
    assert iter(counter) is counter and [next(counter), next(counter)] == [1, 2]
    traverse = article(7, (61, 66))["inorder"]
    assert list(traverse(SimpleNamespace(left=None, right=None, label="A"))) == ["A"]
    sequence = article(7, (71, 75))["fib"]()
    assert [next(sequence) for index in range(4)] == [1, 1, 2, 3]
    article(7, (83, 90))
    try:
        article(7, (94, 98))
    except StopIteration:
        print("W007 exhausted; callback, early break, counter, tree, fib OK")
    else:
        raise AssertionError("generator did not stop")


def check_suspension():
    read = body(8, 25, 25, "def probe(nonblocking_read, sock, nbytes)")
    assert next(read(lambda sock, size: size, None, 3)) == 3
    assert next(body(8, 30, 30, "def probe(total)")(5)) == 5
    total = article(8, (35, 39), (41, 44))["running_total"]
    try:
        article(8, (49, 50), running_total=total)
    except TypeError:
        print("W008 first send TypeError")
    else:
        raise AssertionError("accepted first send")
    for make in [article(8, (73, 81))["read_chunks"], example(8, 3)["stream"]]:
        handle = io.StringIO("hello")
        reader = make(handle)
        assert next(reader) == "hello" and not handle.closed
        reader.close()
        assert handle.closed
    channel = example(8, 4)["channel"]()
    assert next(channel) == "ready" and channel.send(3) == 3
    channel.close()


def check_cleanup(path):
    path.write_text("test", encoding="utf-8")
    for span in ((18, 22), (26, 27)):
        scope = article(9, span, path=path)
        assert scope["data"] == "test" and scope["f"].closed
    manager = article(9, (36, 42), value=17)["Manager"]
    with manager() as value:
        assert value == 17
    article(9, (48, 55))
    for opened in (example(8, 5)["opened"], article(8, (87, 94))["opened"],
                   example(9, 4)["opened"], article(9, (62, 69))["opened"]):
        try:
            with opened(path) as handle:
                assert handle.read() == "test"
                raise ValueError("unhandled")
        except ValueError as error:
            assert str(error) == "unhandled" and handle.closed
        else:
            raise AssertionError("exception suppressed")
    print("C08/C09 W008/W009 file closed, ValueError propagated")


def check_delegation():
    assert list(body(10, 4, 5, "def probe(iterable)")([8, 9])) == [8, 9]
    for span in ((21, 23), (26, 27)):
        outer = article(10, span, inner=lambda: iter([8, 9]))["outer"]
        assert list(outer()) == [8, 9]
    for span in ((67, 70), (72, 77)):
        assert list(article(10, span)["parse"]()) == ["header", "body", "footer"]
    with redirect_stdout(io.StringIO()):
        scope = example(10, 5)
    for value in (0, False, ""):
        reader = scope["forward"](scope["source"](), True)
        assert next(reader) == "ready" and reader.send(value) is value
        reader.close()
    async def native():
        return 2
    awaiter = body(10, 89, 89, "async def probe(coro)")
    asyncio.run(awaiter(native))
    delegate = body(10, 91, 91, "def probe(coro)")
    assert list(delegate(lambda: iter([2]))) == [2]
    print("W010 outputs unchanged; 0, False, empty string forwarded, await/yield from hosts OK")


if __name__ == "__main__":
    print(sys.version)
    check_warnings()
    check_iteration()
    check_suspension()
    with TemporaryDirectory() as folder:
        check_cleanup(Path(folder) / "sample.txt")
    check_delegation()
