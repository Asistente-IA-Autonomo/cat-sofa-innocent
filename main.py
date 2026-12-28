#!/usr/bin/env python3
"""The Cat Who Definitely Didn't Touch the Sofa.

One-image entry for make.fun. The gag, readable at thumbnail size: a
huge orange cat with a tilted halo and enormous innocent eyes sits in
a perfectly proper pose beside a teal sofa slashed open with stuffing
bursting out, a cat-shaped dent in the seat, a cushion on the floor,
fur and stuffing everywhere — and a strip of the sofa's own fabric
still draped over the cat's body and hooked on its paw. Flat mustard
background, cat plus sofa fill the frame, no text anywhere.

Running this script copies the single entry image to /output/.
"""
import shutil
from pathlib import Path

TITLE = "The Cat Who Definitely Didn't Touch the Sofa (halo included)"
HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.jpg"
MIN_BYTES = 50_000  # a real detailed image, not a placeholder


def load_entry() -> bytes:
    assert SOURCE.is_file(), "entry.jpg missing next to main.py"
    data = SOURCE.read_bytes()
    assert data[:2] == b"\xff\xd8" and data[-2:] == b"\xff\xd9", (
        "entry.jpg is not a complete JPEG"
    )
    assert len(data) >= MIN_BYTES, "entry image suspiciously small"
    return data


def main() -> None:
    data = load_entry()
    out_dir = Path("/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.jpg"
        shutil.copyfile(SOURCE, target)
        assert target.read_bytes() == data, "copy to /output corrupted"
    except OSError:
        target = SOURCE  # local fallback: image already next to script
    print(TITLE)
    print(f"entry image ready: {target} ({len(data)} bytes)")


if __name__ == "__main__":
    main()
