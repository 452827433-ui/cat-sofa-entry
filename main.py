"""One Image: The Cat Who Definitely Didn't Touch the Sofa.

Writes the single entry image (1024x1024 PNG, no text) to /output.
The image is drawn by draw_cat.py (pure PIL) and stored as entry.png;
this entry point only copies it, so it runs in the no-network sandbox.
"""

import os
import shutil
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    out = "/output" if os.path.isdir("/output") else os.path.join(os.getcwd(), "output")
    os.makedirs(out, exist_ok=True)
    shutil.copyfile(os.path.join(here, "entry.png"), os.path.join(out, "entry.png"))
    print(f"wrote entry.png to {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
