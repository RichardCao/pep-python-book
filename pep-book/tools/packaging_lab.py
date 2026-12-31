"""Build the book's teaching package without accessing a package index."""

import argparse
import hashlib
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import tomllib
import zipfile
from email.parser import BytesParser

from packaging.tags import sys_tags
from packaging.utils import parse_wheel_filename


PROJECT = """\
[build-system]
requires = ["setuptools==84.2.1"]
build-backend = "bridge"
backend-path = ["."]

[project]
name = "reading-card"
version = "1.0"
dependencies = ["packaging==26.4"]

[project.scripts]
read-card = "card:main"

[tool.setuptools]
py-modules = ["card"]

[dependency-groups]
test = ["reading-card==1.0"]
"""


def run(*args, failure=None, cwd=None):
    result = subprocess.run(args, text=True, cwd=cwd, stdout=subprocess.PIPE,
                            stderr=subprocess.STDOUT, timeout=120)
    print("$", *args)
    print(result.stdout.rstrip())
    if failure is None:
        result.check_returncode()
    elif not result.returncode or failure not in result.stdout:
        raise RuntimeError(f"expected failure: {failure}")
    return result.stdout.strip()


def experiment(root, wheels):
    project = root / "project"
    project.mkdir()
    output = root / "dist"
    output.mkdir()
    os.environ.update(PIP_NO_INDEX="1", PIP_FIND_LINKS=f"{wheels.as_uri()} {output.as_uri()}",
                      PIP_DISABLE_PIP_VERSION_CHECK="1", PIP_NO_CACHE_DIR="1")
    config = project / "pyproject.toml"
    module = project / "card.py"
    module.write_text('def main():\n    print("first")\n')
    bridge = project / "bridge.py"
    bridge.write_text(
        "try:\n    import packaging\nexcept ImportError as error:\n"
        "    print(error)\n    raise\nfrom setuptools.build_meta import *\n"
    )
    config.write_text(PROJECT)
    pip = [sys.executable, "-m", "pip"]
    build = [*pip, "wheel", "--no-deps", "-v", "-w", output, project]
    run(*build, failure="No module named 'packaging'")
    fixed = PROJECT.replace('"setuptools==84.2.1"', '"setuptools==84.2.1", "packaging==26.4"')
    config.write_text(fixed)
    run(*build)
    wheel, = output.glob("*.whl")
    assert parse_wheel_filename(wheel.name)[3].intersection(sys_tags())
    with zipfile.ZipFile(wheel) as archive:
        prefix = "reading_card-1.0.dist-info/"
        metadata = BytesParser().parsebytes(archive.read(prefix + "METADATA"))
        assert metadata["Version"] == "1.0"
        assert metadata.get_all("Requires-Dist") == ["packaging==26.4"]
        for filename in ("METADATA", "WHEEL", "entry_points.txt", "RECORD"):
            print(archive.read(prefix + filename).decode())
    config.write_text(fixed.replace("[project]", '[project]\ndynamic = ["version"]'))
    run(*build, failure="You cannot provide a value for `project.version`")
    config.write_text(fixed)
    editable = root / "edit" / "bin"
    run(sys.executable, "-m", "venv", "--without-pip", editable.parent)
    install = [*pip, "--python", editable / "python", "install", "-e", project]
    run(*install)
    assert run(editable / "read-card") == "first"
    module.write_text('def main():\n    print("second")\n')
    assert run(editable / "read-card") == "second"
    config.write_text(fixed.replace("read-card =", "new-card =").replace(
        'dependencies = [', 'dependencies = ["wheel==0.48.0", '))
    assert not (editable / "new-card").exists()
    run(editable / "python", "-c", "import wheel", failure="ModuleNotFoundError")
    run(*install)
    assert run(editable / "new-card") == "second"
    run(editable / "python", "-c", "import wheel; print(wheel.__version__)")
    lock = root / "pylock.toml"
    run(*pip, "lock", "--group", "test", "-o", lock, cwd=project)
    print(lock.read_text())
    data = tomllib.loads(lock.read_text())
    assert data["lock-version"] == "1.0"
    assert {item["name"] for item in data["packages"]} == {"reading-card", "packaging"}
    for package in data["packages"]:
        assert package["wheels"]
        for entry in package["wheels"]:
            filename = entry.get("name") or entry["url"].split("/")[-1]
            folder = output if package["name"] == "reading-card" else wheels
            assert parse_wheel_filename(filename)[3].intersection(sys_tags())
            target = folder / filename
            assert entry["url"] == target.as_uri()
            assert hashlib.sha256(target.read_bytes()).hexdigest() == entry["hashes"]["sha256"]
    clean = root / "clean" / "bin"
    run(sys.executable, "-m", "venv", "--without-pip", clean.parent)
    run("uv", "pip", "sync", "--offline", "--python", clean / "python", lock)
    assert run(clean / "read-card") == "first"
    run(clean / "python", "-c", "import card, packaging; print(card.__file__, packaging.__version__)")
    script = root / "report.py"
    header = '# /// script\n# dependencies = ["packaging==26.4"]\n# ///\n'
    body = "import packaging\nprint(packaging.__version__)\n"
    script.write_text(header + body)
    run(editable / "python", "-S", script, failure="ModuleNotFoundError")
    launch = ["uv", "run", "--offline", "--no-index", "--find-links", wheels, "--python",
              sys.executable, script]
    assert run(*launch).endswith("26.4")
    script.write_text(header + "\n" + header + body)
    run(*launch, failure="multiple PEP 723 metadata blocks")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("wheels", type=Path)
    options = parser.parse_args()
    with tempfile.TemporaryDirectory() as folder:
        experiment(Path(folder), options.wheels.resolve())
