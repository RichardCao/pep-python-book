from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "chapter-audit"))
from counterexamples import example, snippet

from typing import get_args, get_origin

for value in ("[3]", "[]"):
    exec(snippet(29, 7).replace("[3]", value))
assert get_origin(list[str]) is list and get_args(list[str]) == (str,)
print("origin", get_origin(list[str]))
assert int | list[int] == list[int] | int
for item, union in ((1, int | list[int]), ([], int | list[int]), (1, list[int] | int)):
    try:
        print("C31", item, union, isinstance(item, union))
    except TypeError as error:
        print("C31", item, union, error)
scope = example(33, 1)
exec("draw(Array[Width, Height]())", scope)
print("C33 runtime ok")
