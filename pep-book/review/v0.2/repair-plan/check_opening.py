"""Reproduce the first G1 group with local inputs; never write a real PEP index."""

from contextlib import chdir, redirect_stdout, redirect_stderr
import inspect
import io
from pathlib import Path
import pydoc
import runpy
import subprocess
import sys
from tempfile import TemporaryDirectory
from types import ModuleType
from unittest.mock import patch

from check_articles import article


PLAN = Path(__file__).resolve().parent
sys.path.insert(0, str(PLAN.parent / "chapter-audit"))
from counterexamples import example, snippet


def review_names():
    for line, index, name in ((30, 1, "result"), (32, 2, "first_user_profile")):
        layout = example(3, index)["data"]
        assert article(3, (line, line), data=layout)[name] == "Ada"
    try:
        article(3, (32, 32), data=example(3, 1)["data"])
    except KeyError as error:
        assert error.args == ("users",)
    else:
        raise AssertionError("wrong layout accepted")
    assert article(3, (59, 60))["clean"] == ["guido", "barry", "alyssa"]
    assert article(3, (72, 72), data={"yes": 2, "": 1, "no": 0},
                   **{"f": str, "g": bool, "h": bool})["result"] == {"yes": "2"}
    module = ModuleType("tools")
    module.load_index = lambda: "ok"
    module.render_card = str
    module.parse = module.load = module.run = int
    with patch.dict(sys.modules, tools=module):
        assert article(3, (67, 67))["parse"] is int
        assert example(3, 5)["load"] is int
        assert "load" not in example(3, 6)
        assert example(3, 7)["tools"].load_index() == "ok"
    print("Ada/Ada; mismatch KeyError users; clean, filter, wildcard and explicit imports OK")


def review_style(folder):
    for span in ((24, 25), (27, 27)):
        assert article(4, span)["sys"] is sys
    console = ModuleType("rich.console")
    console.Console = str
    index = ModuleType("pep_book.index")
    index.load_peps = dict
    with patch.dict(sys.modules, {"rich.console": console, "pep_book.index": index}):
        assert article(4, (30, 33))["Console"] is str
        assert example(4, 1)["load_peps"] is dict
    for line in (54, 57):
        assert article(4, (line, line), **{"x": 0})["x"] == 1
    scope = {}
    exec('__value = 0\nclass Card:\n    "docs"\n    __value = 1', scope)
    assert scope["__value"] == 0 and scope["Card"]._Card__value == 1
    assert scope["Card"].__doc__ == "docs"
    fetch = article(4, (71, 78))["load_pep_index"]
    with patch.dict(fetch.__globals__, urlopen=lambda *args, **kwargs: io.BytesIO(b'{"1": {}}')):
        assert fetch() == {"1": {}}
    print("module __value, class _Card__value, __doc__ unchanged; import fixtures and loader OK")
    script = PLAN.parents[2] / "examples/pep8_import_layout_example.py"
    target = folder / "count"
    for flags, expected in (([], "2"), (["--live"], "1"), ([str(target)], "1")):
        output = io.StringIO()
        with patch.object(sys, "argv", [str(script), *flags]), redirect_stdout(output), \
                patch("urllib.request.urlopen", return_value=io.BytesIO(b'{"1": {}}')) as request:
            runpy.run_path(str(script), run_name="__main__")
            assert request.call_count == int(bool(flags))
        assert output.getvalue().strip() == expected
        assert target.exists() == (str(target) in flags)
    assert target.read_text() == "1\n"
    for response in ({"side_effect": TimeoutError()}, {"return_value": io.BytesIO(b"!")}):
        errors = io.StringIO()
        with patch.object(sys, "argv", [str(script), "--live"]), redirect_stderr(errors), \
                patch("urllib.request.urlopen", **response):
            try:
                runpy.run_path(str(script), run_name="__main__")
            except SystemExit as error:
                assert error.code == 2 and "PEP index unavailable" in errors.getvalue()
            else:
                raise AssertionError("expected CLI failure")
    print("samples/live/path: 2/1/1; timeout and malformed JSON: CLI exit 2")


def review_docs(folder):
    card = article(5, (9, 13), (15, 16))["PepCard"]
    assert card.__doc__ == example(5, 1)["PepCard"].__doc__
    assert "Return the display label" in pydoc.render_doc(card)
    assert article(5, (23, 25))["read_card"].__doc__ == "Read a PEP card from disk."
    for span in ((32, 34), (36, 38)):
        assert article(5, span)["normalize"](" Ada ") == "ada"
    assert str(inspect.signature(article(5, (44, 45))["function"])) == "(a, b)"
    assert article(5, (51, 54))["load_index"].__doc__.startswith("Load a PEP index file.")
    source = folder / "data.json"
    source.write_text('{"name": "测试"}', encoding="utf-8")
    assert example(5, 5)["load_index"](source) == {"name": "测试"}
    assert article(5, (77, 80))["read"](source) == example(5, 7)["read_text"](source)
    for flags, expected in (([], "Read a card. True"), (["-OO"], "None True")):
        output = subprocess.check_output([sys.executable, *flags, "-c", snippet(5, 8)], text=True)
        assert output.strip() == expected
        print(output.strip())
    print("docstrings, pydoc, signatures, normalization, UTF-8 and -OO OK")


if __name__ == "__main__":
    print(sys.version)
    with TemporaryDirectory() as directory, chdir(directory):
        review_names()
        review_style(Path(directory))
        review_docs(Path(directory))
