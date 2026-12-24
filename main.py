#!/usr/bin/env python3
"""That's Not Me — a golden retriever denies the sofa cushion.

Writes the finished illustration to /output/entry.png (JPEG bytes).
The picture: a proud golden retriever wearing a wig and beard of white
sofa fluff points at a security-camera monitor that clearly shows the
same dog tearing the teal cushion apart, and says "THAT'S NOT ME."
The wrecked sofa, the torn cushion on the rug and the unimpressed cat
complete the denial.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "thats-not-me.jpg")
DESTINATION = "/output/entry.png"


def render(destination=DESTINATION):
    folder = os.path.dirname(destination)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(SOURCE, "rb") as src:
        data = src.read()
    if not data.startswith(b"\xff\xd8") or not data.endswith(b"\xff\xd9"):
        raise ValueError("thats-not-me.jpg is not a whole JPEG image")
    if len(data) > 1048576:
        raise ValueError("thats-not-me.jpg exceeds the 1 MiB gate cap")
    with open(destination, "wb") as out:
        out.write(data)
    return len(data)


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    destination = argv[0] if argv else DESTINATION
    size = render(destination)
    print(f"wrote {destination} ({size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
