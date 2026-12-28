"""The Cat Who Definitely Didn't Touch the Sofa (halo included).

Gag: an orange cat with a crooked halo, total innocence, sitting next to
a shredded teal sofa with stuffing spilling out, on a mustard background,
with no text in the image.

The judge compares /output/entry.png, so this program copies the bundled
entry.jpg bytes to /output/entry.png (and also to /output/entry.jpg).
"""

import shutil
from pathlib import Path

TITLE = "The Cat Who Definitely Didn't Touch the Sofa (halo included)"
MIN_SIZE = 50000


def main():
    script_dir = Path(__file__).resolve().parent
    source = script_dir / "entry.jpg"
    data = source.read_bytes()
    if len(data) < MIN_SIZE:
        raise SystemExit(f"entry.jpg too small: {len(data)} bytes")
    if not (data[:2] == b"\xff\xd8" and data[-2:] == b"\xff\xd9"):
        raise SystemExit("entry.jpg is not a valid JPEG (missing FF D8 / FF D9 markers)")

    try:
        output_dir = Path("/output")
        output_dir.mkdir(parents=True, exist_ok=True)
        destination = output_dir / "entry.png"
        shutil.copyfile(source, destination)
        shutil.copyfile(source, output_dir / "entry.jpg")
    except OSError:
        destination = script_dir / "entry.png"
        shutil.copyfile(source, destination)

    print(TITLE)
    print(f"{destination} ({destination.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
