from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "chapter-audit"))
from counterexamples import example, snippet

from contextvars import ContextVar
from importlib.util import find_spec
scope = example(9, 1)
assert scope["record"](scope["Loan"](suppress=True), True) == "discarded"
for version in ("name, /,", "name,"):
    scope = {}
    exec(snippet(14, 7).split("print(")[0].replace("name, /,", version), scope)
    for args in (("card",), ()):
        try:
            print("C14", version, args, scope["label"](*args, name="source"))
        except TypeError as error:
            print("C14", version, args, error)
assert find_spec("sys").submodule_search_locations is None
scope = example(24, 7, ContextVar=ContextVar)
locale = scope["locale"]
print("C24", locale.get(), eval(snippet(24, 8), scope))
