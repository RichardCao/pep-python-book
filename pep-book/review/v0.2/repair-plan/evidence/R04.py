from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "chapter-audit"))
from counterexamples import example, snippet

for index, key in ((1, "result"), (2, "first_user_profile")):
    value = example(3, index)[key]
    assert value == "Ada"
    print("C03", key, value)
for index in (3, 4):
    scope = example(3, index)
    config = scope["config"]
    assert (config.timeout, config.retries) == (30, 3)
    print("C03", config.timeout, config.retries)
try:
    scope["Config"]()
except TypeError as error:
    print(error)
else:
    raise AssertionError("unexpected defaults")

parse = example(5, 6)["parse_pep_number"]
assert parse("257") == 257 and parse.__doc__
try:
    parse("²")
except ValueError:
    print("C05", parse.__doc__, "²".isdigit(), "²".isdecimal())
else:
    raise AssertionError("unexpected digit")
for votes in (3, 4):
    print("C45 votes", votes, "general", votes > 5 / 2, "ejection", votes * 3 >= 10)
