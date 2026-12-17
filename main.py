"""Deny Everything: The Cat on the Keyboard.

One original picture: a chubby orange tabby sits on the keyboard,
one paw still planted on the keys, the other raised in denial,
while the monitor behind glows with the gibberish it just typed
above a red SEND button addressed to everyone. The program
writes that picture to /output/entry.png.
"""

import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.jpg")
    if os.path.isdir("/output"):
        dest = "/output/entry.png"
    else:
        dest = os.path.join(here, "entry.png")
    # The gate takes at most 1 MiB; the shipped picture is ~310 KB.
    size = os.path.getsize(source)
    if size > 1024 * 1024:
        raise ValueError(f"entry picture is {size} bytes, over the 1 MiB gate")
    os.makedirs(os.path.dirname(dest) or ".", exist_ok=True)
    shutil.copyfile(source, dest)


if __name__ == "__main__":
    main()
