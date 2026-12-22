#!/usr/bin/env python3
"""Copy the TikZ figures of a BU5300 lecture deck into _tikz/.

The decks (Beamer, with speaker notes) are not part of this repository, so
the path to the .tex file is an argument:

    python3 tools/deck_figures.py path/to/BU5300_Lecture1_v1.10.tex 01
    sh _tikz/build.sh 01

Which frame becomes which figure is listed per chapter in
tools/figures/NN.json: {"fig-NN-slug": "Frame title", ...}. A frame title that is missing,
ambiguous or without a tikzpicture stops the script. The TikZ code is copied
unchanged; only the frame around it (scaling, caption line) is dropped.
"""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent


def frames(tex):
    for m in re.finditer(r"\\begin\{frame\}(?:\[[^\]]*\])?\{(.+?)\}\s*\n(.*?)\\end\{frame\}", tex, re.S):
        # speaker notes are not part of the figure (and never leave the deck)
        yield m.group(1), m.group(2).split("\\note{")[0]


def main():
    deck, chapter = pathlib.Path(sys.argv[1]), sys.argv[2]
    wanted = json.loads((ROOT / f"tools/figures/{chapter}.json").read_text())
    found = list(frames(deck.read_text()))
    for name, title in wanted.items():
        hits = [body for t, body in found if t == title]
        if len(hits) != 1:
            sys.exit(f"{name}: {len(hits)} frames titled {title!r}")
        pics = re.findall(r"[ \t]*\\begin\{tikzpicture\}.*?\\end\{tikzpicture\}", hits[0], re.S)
        if len(pics) != 1:
            sys.exit(f"{name}: {len(pics)} tikzpictures in {title!r}")
        (ROOT / f"_tikz/{name}.tikz").write_text(f"% {deck.name}: {title}\n{pics[0].strip()}\n")
        print("copied", name)


if __name__ == "__main__":
    main()
