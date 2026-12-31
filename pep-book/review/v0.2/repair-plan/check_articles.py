"""Exercise the published text rather than a separately maintained example."""

import asyncio
import io
import logging
from pathlib import Path
import re
import runpy


ARTICLES = Path(__file__).resolve().parents[3] / "final/articles/wechat"


def article(unit, *ranges, **bindings):
    lines = next(ARTICLES.glob(f"{unit:03}-*.txt")).read_text().splitlines()
    source = "\n".join("\n".join(lines[start - 1:end]) for start, end in ranges)
    print(f"W{unit:03}", ranges, flush=True)
    exec(compile(source, f"W{unit:03}", "exec"), bindings)
    return bindings


def run():
    for span in ((40, 44), (47, 52)):
        config = article(3, span)["config"]
        assert (config.timeout, config.retries) == (30, 3)
    parse = article(5, (66, 72))["parse_pep_number"]
    assert parse("257") == 257
    try:
        parse("²")
    except ValueError:
        print("rejected non-decimal")
    else:
        raise AssertionError("unexpected digit")
    stream = article(8, (57, 61), (63, 65))["g"]
    stream.close()
    outer = article(10, (51, 57), (59, 59))["outer"]
    assert list(outer()) == ["a", "b", "count=2"]
    for span in ((44, 47), (49, 51)):
        source = next(ARTICLES.glob("011-*.txt")).read_text().splitlines()
        seen = []
        scope = {"func": "old"}
        scope["g"] = scope["f"] = lambda wrapped: seen.append(scope["func"] == "old") or wrapped
        exec("\n".join(source[span[0]-1:span[1]]), scope)
        assert seen == [span[0] == 44] * 2
        print("W011", span, seen)
    for level in (logging.WARNING, logging.DEBUG):
        logger = logging.Logger("article", level=level)
        output = io.StringIO()
        logger.addHandler(logging.StreamHandler(output))
        for index, span in enumerate(((35, 35), (37, 37), (39, 41))):
            calls = []
            article(12, span, logger=logger, expensive=lambda: calls.append(True) or "value")
            assert len(calls) == int(level == logging.DEBUG or index < 2)
        print(level, output.getvalue().splitlines())
        assert output.getvalue().count("payload=value") == (3 if level == logging.DEBUG else 0)
    article(12, (49, 55))
    for span in ((22, 22), (25, 26), (29, 32)):
        scope = dict(pattern=re.compile("(a)"))
        for data, expected in (("a", "a"), ("b", None)):
            scope["data"] = data
            scope = article(13, span, **scope)
            assert scope["group"] == expected
    assert article(15, (5, 8))["echo"](0) == 0
    event = {"type": "click", "x": 2}
    try:
        article(15, (14, 19))["describe"](event)
    except KeyError as error:
        assert error.args == ("y",)
    else:
        raise AssertionError("missing y")
    assert article(15, (22, 29))["describe"](event) == "unknown"
    assert asyncio.run(article(22, (19, 21))["coro"]) == 42
    async def consume(stream):
        return [item async for item in stream]
    assert asyncio.run(consume(article(23, (38, 40), (44, 44))["agen"])) == [0, 1, 2]
    injection = article(32, (33, 40), (52, 60))
    wrapped = injection["with_request"](lambda request, value: (type(request), value))
    assert wrapped(7) == (injection["Request"], 7)
    scope = article(34, (29, 38), (40, 43), (45, 45), (49, 50))
    circle = scope["circle"]
    assert type(circle) is scope["Circle"] and (circle.scale, circle.radius) == (2.0, 4.0)
    root = ARTICLES.parents[2]
    parser = runpy.run_path(str(root / "examples/inline_script_metadata_example.py"))["read_script_metadata"]
    heading = runpy.run_path(str(root / "tools/validate_outputs.py"))["has_markdown_heading"]
    source = next(ARTICLES.glob("043-*.txt")).read_text()
    metadata = parser(source)
    assert metadata == {"requires-python": ">=3.11", "dependencies": ["requests<3", "rich"]}
    assert not heading(source)
    assert heading(source + "\n## 标题") and heading("# 普通标题\n" + source)
    assert heading(source.replace("# /// script", "# /// unknown"))
    assert heading(source.replace('#   "rich",', '# 非法 TOML'))
    assert heading(source + "\n" + source)
    print("W043", ((11, 17),))
    print("metadata", metadata, "heading and malformed block checks passed")


if __name__ == "__main__":
    run()
