"""Reproduce the v0.2 fence review from the repository root on CPython 3.11."""

import argparse
import ast
import configparser
import contextlib
import io
from pathlib import Path
import re
import subprocess
import sys
import textwrap
import tomllib
from types import SimpleNamespace


ROOT = Path(__file__).resolve().parents[4]
BOOK = ROOT / "pep-book/final/book/chapters"
EXPECTED = {
    (13, 8): SyntaxError, (15, 4): SyntaxError, (16, 1): ExceptionGroup, (16, 5): SyntaxError,
    (23, 5): SyntaxError, (27, 4): NameError, (27, 11): SyntaxError, (27, 12): SyntaxError,
    (28, 7): TypeError, (29, 5): TypeError, (31, 6): TypeError, (31, 7): TypeError,
}
FRAGMENTS = {
    (3, 5), (3, 6), (3, 7), (4, 1), (10, 1), (10, 6), (13, 1),
    (17, 1), (17, 4), (18, 1), (18, 2), (18, 3), (18, 4),
    (19, 1), (19, 2), (19, 3), (20, 4), (22, 4), (22, 5), (22, 6),
    (23, 6), (24, 6), (27, 3), (35, 10)
}


def blocks(folder):
    for path in sorted(folder.glob("*.md")):
        chapter = int(path.name.split("-")[0])
        numbers = {}
        content = path.read_text()
        for match in re.finditer(r"^" + chr(96) * 3 + r"(\w*)\n(.*?)\n" + chr(96) * 3 + r"$",
                                 content, re.M | re.S):
            language, body = match.groups()
            numbers[language] = numbers.get(language, 0) + 1
            yield chapter, numbers[language], language, content.count("\n", 0, match.start()) + 1, body


def probe(chapter, index, source, scope, options):
    key = chapter, index
    if key == (12, 9) or chapter == 35 and index > 1:
        try:
            compile(source, "<3.11>", "exec")
        except SyntaxError:
            pass
        else:
            raise AssertionError("3.11 accepted new syntax")
        if key == (35, 10):
            result = subprocess.run([options.python312, "-c", source],
                                    capture_output=True, text=True)
            assert result.returncode and "TypeError: Cannot inherit from Generic" in result.stderr
            return "3.11 SyntaxError；3.12 TypeError"
        result = subprocess.run([options.python312, "-c", source], capture_output=True, text=True, check=True)
        if key == (12, 9):
            assert result.stdout.strip() == "count=007"
        return "3.11 SyntaxError；3.12 执行通过 " + result.stdout.strip()
    if key in FRAGMENTS:
        if key == (13, 1):
            return "记法：不是合法独立语句"
        ast.parse(source)
        return "AST 解析；需宿主/不执行"
    if key in {(13, 6), (15, 5), (15, 8), (15, 10), (15, 11), (15, 14)}:
        source = "def fragment(value=None):\n" + textwrap.indent(source, "    ")
    if key in {(15, 9), (15, 13)}:
        source = "def fragment(value):\n    match value:\n" + textwrap.indent(source, "        ")
    if key == (15, 12):
        declaration, body = source.split("match point:")
        source = declaration + "def fragment(point):\n    match point:\n" + textwrap.indent(body, "    ")
    if key in {(22, 2), (23, 4)}:
        source = "async def fragment():\n" + textwrap.indent(source, "    ") + "\nasyncio.run(fragment())"
    if key in {(13, 4), (13, 5)}:
        scope["file"] = io.StringIO("input")
    if key == (15, 6):
        source += "\nbefore = describe"
    if key == (20, 2):
        exec("import json as module", scope)
    if key == (27, 4):
        scope.pop("x", None)
    if key == (27, 10):
        scope.update(obj=SimpleNamespace(), data={})
    if key == (5, 8):
        output = subprocess.check_output([sys.executable, "-OO", "-c", source], text=True)
        assert output.strip() == "None True"
    if key == (27, 8):
        for interpreter in (sys.executable, options.python314):
            for future in ("", "from __future__ import annotations\n"):
                output = subprocess.check_output([interpreter, "-c", future + source], text=True)
                if future:
                    assert "'mark()'" in output and "evaluated" not in output
                else:
                    assert output.startswith("evaluated") == (interpreter == sys.executable)
                print(interpreter, bool(future), output.strip())
    captured = io.StringIO()
    try:
        with contextlib.redirect_stdout(captured):
            exec(compile(source, f"C{chapter:02}/{index}", "exec"), scope)
    except Exception as error:
        if type(error) is not EXPECTED.get(key):
            raise
        return type(error).__name__ + ": " + str(error)
    if key in EXPECTED:
        raise AssertionError(key)
    return "执行/定义通过 " + captured.getvalue().strip()


def fixtures(chapter):
    setup = {
        4: "x = 1",
        11: "f = g = lambda func: func\nretry = lambda times: f",
        12: "from datetime import date\ndate=date.today()\nvalue=42\nname='Ada'\nage=8\nwidth=8\nprecision=2\nimport logging\nlogger=logging.getLogger()\nexpensive=lambda: 42",
        13: "import re\npattern=re.compile('(a)')\ndata='a'\nprocess=print\nitems=[1,2]\nnormalize=int\nf=int\nx=42",
        15: "value=1",
        17: "import sys",
        20: "import json; submodule_search_locations=json.__spec__.submodule_search_locations",
        22: "import asyncio",
        23: "import asyncio\nvalues=[1,2]",
        27: "row=('Ada', 18)",
        29: "value=[]",
    }
    scope = {"__name__": "__main__"}
    exec(setup.get(chapter, ""), scope)
    return scope


def compare(scope):
    for raw in (dict(type="click", x=2, y=3), dict(type="click", x=2),
                dict(type="click", y=3), dict(type="click", x=2, y=3, id=4), None):
        for name in ("before", "describe"):
            try:
                answer = scope[name](raw)
            except KeyError as error:
                answer = repr(error)
            print("C15", name, raw, answer)
    assert scope["choose"](0) == "zero"


def variants(scopes):
    examples = {(chapter, index): source for chapter, index, language, line, source in blocks(BOOK)
                if language == "python"}
    for delegate in (True, False):
        for action in ("throw", "close"):
            channel = scopes[8]["channel"]()
            reader = scopes[10]["forward"](channel, delegate)
            assert next(reader) == "ready"
            if action == "throw":
                try:
                    assert reader.throw(ValueError()) == "retry" and delegate
                except ValueError:
                    assert not delegate
            reader.close()
            assert (channel.gi_frame is None) == delegate
            channel.close()
            print("C10", delegate, action, "passed")
    assert list(scopes[10]["outer"]()) == ["a", "b", "count=2"]
    print("M10", list(scopes[10]["forward"](iter_pair(), True)))
    source = examples[11, 6].replace('@layer("log")\n@layer("retry")', '@layer("retry")\n@layer("log")')
    capture = io.StringIO()
    with contextlib.redirect_stdout(capture):
        exec(source, {})
    assert capture.getvalue().splitlines().count("read") == 2
    print("C11 swapped", capture.getvalue().splitlines())
    assert scopes[14]["label"]("card", name="source")[1] == {"name": "source"}
    try:
        scopes[14]["label"](name="card")
    except TypeError:
        print("C14 positional only: TypeError")
    else:
        raise AssertionError("missing positional argument")
    source = examples[24, 11].replace("    child = asyncio.create_task(audit(gate))", "    pending = audit(gate)")
    exec(source.replace("    gate.set()", "    child = asyncio.create_task(pending)\n    gate.set()"), {})
    print("M15", scopes[15]["choose"](0))
    print("C31 first", isinstance(1, int | list[int]))
    try:
        exec(examples[12, 9].replace('["count"]', "['count']").replace(": 7}", ': "7"}'), {})
    except ValueError:
        print("C12 ValueError on d")
    else:
        raise AssertionError("format accepted a string")
    try:
        scopes[9]["record"](scopes[9]["Loan"](), True)
    except ValueError:
        print("C09 propagated")
    else:
        raise AssertionError("missing exception")


def iter_pair():
    yield 8
    yield 9
    return 2


def main(options):
    scopes = {}
    failures = []
    for chapter, index, language, line, source in blocks(BOOK):
        if chapter not in scopes:
            scopes[chapter] = fixtures(chapter)
        scope = scopes[chapter]
        key = f"C{chapter:02}-{language}{index}"
        try:
            if language == "python":
                result = probe(chapter, index, source, scope, options)
            elif language == "toml":
                if source.startswith("{"):
                    source = "entry = " + source
                tomllib.loads(source)
                result = "TOML 语法；非模式认证"
            elif language == "ini":
                configparser.ConfigParser(interpolation=None).read_string(source)
                result = "INI 语法"
            elif language == "bash":
                subprocess.run(["bash", "-n"], input=source, text=True, check=True)
                result = "shell 语法；命令运行另记"
            else:
                result = "阅读材料；非程序"
            print(key, line, result.replace("\n", " / "))
        except Exception as error:
            failures.append(key)
            print(key, line, "ERROR", repr(error))
    assert not failures, failures
    compare(scopes[15])
    variants(scopes)
    print("C09", scopes[9]["record"](scopes[9]["Loan"]()))
    for fail, suppress in ((True, False), (False, False), (False, True)):
        try:
            with scopes[9]["Loan"](suppress, fail) as (left, right):
                raise AssertionError("unreachable")
        except (OSError, ValueError) as error:
            print("M09", type(error).__name__)
        else:
            print("M09 suppressed")
    for raw in (dict(type="click", x=2), dict(type="click", x=2, y=False), dict(type="click", x=2, y=0)):
        try:
            print("C30", scopes[30]["parse_click"](raw))
        except ValueError as error:
            print("C30", error)
    for interpreter in (sys.executable, options.python312, options.python314):
        print(subprocess.check_output([interpreter, ROOT / "pep-book/examples/type_parameter_syntax_example.py"],
                                      text=True).splitlines()[-1])
    for option in ([], ["-X", "gil=1"]):
        print(subprocess.check_output([options.python314, *option, ROOT / "pep-book/examples/optional_gil_example.py"],
                                      text=True))
    print(sys.version)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("python312")
    parser.add_argument("python314")
    main(parser.parse_args())
