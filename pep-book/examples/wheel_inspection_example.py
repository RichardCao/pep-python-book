"""Create and inspect a tiny wheel archive."""

from __future__ import annotations

import base64
import csv
import hashlib
import io
import tempfile
import zipfile
from pathlib import Path


WHEEL_NAME = "demo_pkg-0.1.0-py3-none-any.whl"
DIST_INFO = "demo_pkg-0.1.0.dist-info"


def hash_record(data: bytes) -> tuple[str, str]:
    digest = hashlib.sha256(data).digest()
    encoded = base64.urlsafe_b64encode(digest).rstrip(b"=").decode("ascii")
    return f"sha256={encoded}", str(len(data))


def build_demo_wheel(path: Path) -> None:
    files = {
        "demo_pkg/__init__.py": b'__version__ = "0.1.0"\n',
        f"{DIST_INFO}/METADATA": (
            b"Metadata-Version: 2.1\n"
            b"Name: demo-pkg\n"
            b"Version: 0.1.0\n"
        ),
        f"{DIST_INFO}/WHEEL": (
            b"Wheel-Version: 1.0\n"
            b"Generator: pep-book-example\n"
            b"Root-Is-Purelib: true\n"
            b"Tag: py3-none-any\n"
        ),
    }

    record_rows: list[list[str]] = []
    for name, data in files.items():
        digest, size = hash_record(data)
        record_rows.append([name, digest, size])
    record_rows.append([f"{DIST_INFO}/RECORD", "", ""])

    record_buffer = io.StringIO()
    writer = csv.writer(record_buffer, lineterminator="\n")
    writer.writerows(record_rows)
    files[f"{DIST_INFO}/RECORD"] = record_buffer.getvalue().encode("utf-8")

    with zipfile.ZipFile(path, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        for name, data in files.items():
            archive.writestr(name, data)


def main() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        wheel_path = Path(tmp) / WHEEL_NAME
        build_demo_wheel(wheel_path)

        print(f"wheel: {wheel_path.name}")
        with zipfile.ZipFile(wheel_path) as archive:
            for name in archive.namelist():
                print(f"  {name}")

            print("\nWHEEL metadata:")
            print(archive.read(f"{DIST_INFO}/WHEEL").decode("utf-8").strip())

            print("\nRECORD:")
            print(archive.read(f"{DIST_INFO}/RECORD").decode("utf-8").strip())


if __name__ == "__main__":
    main()

