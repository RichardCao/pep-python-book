"""Parse a PEP 723 inline script metadata block."""

from __future__ import annotations

import re
import tomllib


SCRIPT = """
# /// script
# requires-python = ">=3.11"
# dependencies = [
#   "requests<3",
#   "rich",
# ]
# ///

print("hello")
"""

REGEX = r"(?m)^# /// (?P<type>[a-zA-Z0-9-]+)$\s(?P<content>(^#(| .*)$\s)+)^# ///$"


def read_script_metadata(script: str) -> dict[str, object] | None:
    matches = [m for m in re.finditer(REGEX, script) if m.group("type") == "script"]
    if len(matches) > 1:
        raise ValueError("multiple script metadata blocks")
    if not matches:
        return None

    content = "".join(
        line[2:] if line.startswith("# ") else line[1:]
        for line in matches[0].group("content").splitlines(keepends=True)
    )
    return tomllib.loads(content)


def main() -> None:
    metadata = read_script_metadata(SCRIPT)
    print(f"requires-python: {metadata['requires-python']}")
    print("dependencies:")
    for dependency in metadata["dependencies"]:
        print(f"  {dependency}")


if __name__ == "__main__":
    main()
