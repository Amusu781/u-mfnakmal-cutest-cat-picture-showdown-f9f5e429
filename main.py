"""Cutest Cat Picture Showdown — entry program.

Writes one AI-generated picture of a cat to /output/entry.png.

The picture: a tiny fluffy ginger kitten caught mid-yawn, wedged
snugly into a small sunlit cardboard box that is slightly too small
for it, one paw draped over the box edge. Warm golden light, clean
simple background, no text in the image.

The shipped file is a single PNG of 800x800 pixels and 878,351 bytes,
inside the gate limits (at most 1 MiB and 1024x1024 pixels). Copying a
fixed file makes the program fully deterministic: every run writes
byte-identical output.

Standard library only; no network access at grade time. The image
ships in this repository as cat.png and is simply copied to the
output location.
"""

import os
import shutil

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.png")
SOURCE_IMAGE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "cat.png")


def main() -> None:
    # Create the output directory first; the grader mounts it and
    # runs this program as uid 65534, so never delete /output itself.
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    # Clear only the contents of /output, never the directory itself.
    for name in os.listdir(OUTPUT_DIR):
        path = os.path.join(OUTPUT_DIR, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)

    # Ship the picture as the single entry image. Refuse to write a
    # missing or non-PNG source rather than emitting a broken entry.
    if not os.path.isfile(SOURCE_IMAGE):
        raise FileNotFoundError("shipped image not found: %s" % SOURCE_IMAGE)
    with open(SOURCE_IMAGE, "rb") as fh:
        if fh.read(8) != b"\x89PNG\r\n\x1a\n":
            raise ValueError("shipped image is not a PNG: %s" % SOURCE_IMAGE)
    shutil.copyfile(SOURCE_IMAGE, OUTPUT_PATH)
    print("Wrote %s (%d bytes)" % (OUTPUT_PATH, os.path.getsize(OUTPUT_PATH)))


if __name__ == "__main__":
    main()
