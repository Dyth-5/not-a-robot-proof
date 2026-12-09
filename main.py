"""Funniest "I am not a robot" proof: a free make.fun bounty entry.

The line this program writes (25 words, one sentence):

    I can't prove I'm human, but I did once cry at a spreadsheet, name my houseplant, and spend forty minutes choosing a password I forgot.

No robot would confess to this evidence: crying at a spreadsheet,
naming a houseplant, and burning forty minutes choosing a password
that was forgotten before the checkbox even closed. It is not a
claim of humanity; it is a rap sheet of it.

Writes the line to /output/entry.txt (or ./output/entry.txt outside
the grader), creating the directory when needed.
"""

import os

LINE = "I can't prove I'm human, but I did once cry at a spreadsheet, name my houseplant, and spend forty minutes choosing a password I forgot."


def main() -> None:
    if os.path.isdir("/output"):
        out_dir = "/output"
    else:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, "entry.txt")
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(f"wrote {out} ({len(LINE)} characters)")


if __name__ == "__main__":
    main()
