from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "chapter-audit"))
from counterexamples import example, snippet

import subprocess

source = snippet(22, 3)
for call, expected in (
    (source, "created direct waiting scheduled"),
    (source.replace('    await greet("direct")', '    await asyncio.sleep(0)\n    await greet("direct")'),
     "created scheduled direct waiting"),
    (source.replace("    task = asyncio.create_task(pending)",
                    "    async with asyncio.TaskGroup() as group:\n        task = group.create_task(pending)"),
     "created scheduled direct waiting"),
):
    output = subprocess.check_output([sys.executable, "-c", call], text=True)
    assert output.split() == expected.split()
    print("C22", output.split())

example(23, 7)
scope = {}
for index in range(2, 7):
    exec(snippet(28, index), scope)
for force in ("force: bool", "force: bool = False"):
    try:
        exec(snippet(28, 7).replace("force: bool", force), scope)
    except TypeError as error:
        assert "force" in str(error) and "=" not in force
        print(error)
    else:
        assert "=" in force
        print("C28 default accepted")
scope = {}
for index in range(1, 7):
    exec(snippet(32, index), scope)
print("C32 no fixtures")
