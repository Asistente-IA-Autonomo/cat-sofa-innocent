#!/usr/bin/env python3
"""The Cat Who Definitely Didn't Touch the Sofa.

Entry for the make.fun one-image bounty: a halo-wearing orange cat sits
in perfect innocence beside a shredded teal sofa, sofa fabric still
draped over its own body. Copies the entry image to /output/.
"""
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.jpg"


def main() -> None:
    assert SOURCE.is_file(), "entry.jpg missing next to main.py"
    data = SOURCE.read_bytes()
    assert data[:2] == b"\xff\xd8", "entry.jpg is not a JPEG"
    out_dir = Path("/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.jpg"
        shutil.copyfile(SOURCE, target)
    except OSError:
        target = HERE / "entry.jpg"
    print(f"entry image ready: {target} ({len(data)} bytes)")


if __name__ == "__main__":
    main()
