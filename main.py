"""Write the Shiba barista picture to the entry output.

The bundled JPEG is 1024x1024 and well under the 1 MiB gate; the
program only copies it, byte for byte, to entry.png.
"""

import os
import shutil

MAX_BYTES = 1024 * 1024


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.jpg")
    size = os.path.getsize(source)
    if size > MAX_BYTES:
        raise SystemExit(f"entry.jpg is {size} bytes, over the 1 MiB gate")
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(source, os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()
