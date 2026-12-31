from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "chapter-audit"))
from counterexamples import example, snippet

import subprocess
import tempfile

with tempfile.TemporaryDirectory() as directory:
    path = Path(directory) / "tree.py"
    source = Path("pep-book/examples/simple_generator_example.py").read_text()
    path.write_text(source.replace('print(" ".join(inorder(tree)))',
                    "reader = inorder(tree)\n    print(next(reader))\n    tree.right = None\n    print(list(reader))"))
    result = subprocess.check_output([sys.executable, path], text=True)
    assert result.splitlines() == ["A", "['B']"]
    print("C07", result)

for count, tail in ((1, None), (0, "stream.close()"), (1, "next(stream)\nstream.close()")):
    source = snippet(8, 4)
    if tail:
        source = "\n".join(source.splitlines()[:-3]) + "\n" + tail
    result = subprocess.check_output([sys.executable, "-c", source], text=True)
    assert result.count("release") == count
    print("C08", result.splitlines())

assert example(15, 1)["echo"](0) == 0
assert example(15, 3)["choose"](0) == "zero"
try:
    compile(snippet(15, 4), "choose", "exec")
except SyntaxError as error:
    print("C15", error)
else:
    raise AssertionError("unreachable branch")
event = {"type": "click", "y": 3}
try:
    example(15, 6)["describe"](event)
except KeyError as error:
    assert error.args == ("x",)
    print("C15", error)
else:
    raise AssertionError("missing x")
assert example(15, 7)["describe"](event) == "unknown"
example(21, 2)
print("combining", len("e\u0301"), len("e\u0301".encode()))
