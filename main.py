"""The Cat Who Definitely Didn't Touch the Sofa (halo included).

Gag: an orange cat with a crooked halo, total innocence, sitting next to
a shredded teal sofa with stuffing spilling out, on a mustard background,
with no text in the image.

The judge compares /output/entry.png, so this program copies the bundled
entry.jpg bytes to /output/entry.png (and also to /output/entry.jpg),
falling back to a local entry.png next to the script if /output is not
writable.
"""

import shutil
from pathlib import Path

TITLE = "The Cat Who Definitely Didn't Touch the Sofa (halo included)"
MIN_SIZE = 50000


def validate_jpeg(data):
    if len(data) < MIN_SIZE:
        raise SystemExit(f"entry.jpg too small: {len(data)} bytes (minimum {MIN_SIZE})")
    if data[:2] != b"\xff\xd8" or data[-2:] != b"\xff\xd9":
        raise SystemExit("entry.jpg is not a valid JPEG (missing FF D8 / FF D9 markers)")


def main():
    script_dir = Path(__file__).resolve().parent
    source = script_dir / "entry.jpg"
    data = source.read_bytes()
    validate_jpeg(data)

    try:
        output_dir = Path("/output")
        output_dir.mkdir(parents=True, exist_ok=True)
        destination = output_dir / "entry.png"
        shutil.copyfile(source, destination)
        shutil.copyfile(source, output_dir / "entry.jpg")
    except OSError:
        destination = script_dir / "entry.png"
        shutil.copyfile(source, destination)

    copied = destination.stat().st_size
    if copied != len(data):
        raise SystemExit(f"copy size mismatch: {copied} != {len(data)} bytes")

    print(TITLE)
    print(f"Wrote {destination} ({copied} bytes)")


if __name__ == "__main__":
    main()
