"""Halo of Fluff - one proud golden retriever, zero words.

Copies the shipped 1024x1024 entry image to /output/entry.png
using only the Python standard library.
"""

import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    os.makedirs("/output", exist_ok=True)
    destination = "/output/entry.png"
    shutil.copyfile(source, destination)


if __name__ == "__main__":
    main()
