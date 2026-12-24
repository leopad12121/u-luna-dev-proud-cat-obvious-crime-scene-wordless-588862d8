"""Write the entry image: a proud cat at an obvious crime scene.

The picture is an editorial-cartoon grey tabby sitting bolt
upright and smug beside a toppled terracotta flowerpot, one
paw resting on the rim like a trophy, a soil smudge on its
nose, a leaf on its head, the plant upside down with roots in
the air and a trail of soil pawprints leading straight to its
clean white paws. Eight scene concepts, the pick and the
revision are recorded in CANDIDATES.md. The image was made
with an image model (allowed by the rules) and is shipped as
entry.png beside this program; this program copies it to the
gate path.
"""

import os
import shutil


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    # Gate: a whole PNG/JPEG, 1024x1024, at most 1 MiB.
    assert 0 < os.path.getsize(src) <= 1_048_576
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(src, "/output/entry.png")
    # The grader reads /output as another user: keep it readable.
    os.chmod("/output/entry.png", 0o644)


if __name__ == "__main__":
    main()
