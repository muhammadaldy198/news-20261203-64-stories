#!/usr/bin/env python3
"""Copy the rendered broadsheet image to /output/entry.png."""
import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    os.makedirs("/output", exist_ok=True)
    # Deterministic: the same entry.png bytes are written on every run.
    shutil.copyfile(source, "/output/entry.png")


if __name__ == "__main__":
    main()
