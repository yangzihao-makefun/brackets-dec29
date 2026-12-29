# Balanced brackets, one verdict per line. Only the six
# bracket characters count; everything else is ignored,
# wherever it stands. A stack of openers (a plain list, so
# deep nests cannot run out of call stack) decides each line:
# a closer must match the most recent opener, and the stack
# must be empty at the end of the line.
#
# Lines end at LF and nowhere else, so the text is split on
# "\n" only -- never splitlines, which would also cut at
# vertical tabs and Unicode separators that are ordinary
# characters here. The file ends with one LF; the empty piece
# after it is not a line, but an empty line before it is.

import os

OPENERS = {"(": ")", "[": "]", "{": "}"}
CLOSERS = {")", "]", "}"}


def balanced(line):
    stack = []
    for char in line:
        if char in OPENERS:
            stack.append(OPENERS[char])
        elif char in CLOSERS:
            if not stack or stack.pop() != char:
                return False
    return not stack


def main():
    names = [n for n in os.listdir("/input") if n.endswith(".in")]
    name = sorted(names)[0]
    with open(os.path.join("/input", name), encoding="utf-8") as fh:
        text = fh.read()
    lines = text.split("\n")
    if lines and lines[-1] == "":
        lines.pop()
    answers = ["true" if balanced(line) else "false" for line in lines]
    os.makedirs("/output", exist_ok=True)
    out_name = name[:-3] + ".out"
    with open(os.path.join("/output", out_name), "w", encoding="utf-8") as fh:
        fh.write("\n".join(answers) + "\n")


if __name__ == "__main__":
    main()

# Revision: empty-line handling rechecked -- a file ending
# in two LFs yields a final empty line and a true verdict.
