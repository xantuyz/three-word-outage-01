#!/usr/bin/env python3
"""Write the three-word production outage alert to entry.txt."""

import os
import sys
from pathlib import Path

ALERT = "Autoscaler Scaled Down (zero successful requests looked peaceful)"


def check_alert(text):
    """Guard the judged form: three words, then a brief reason in parens."""
    if "\n" in text or "\r" in text:
        raise ValueError("alert must be a single line")
    if not 1 <= len(text) <= 140:
        raise ValueError("alert must be 1-140 characters")
    if text.count("(") != 1 or text.count(")") != 1 or not text.endswith(")"):
        raise ValueError("alert needs exactly one parenthetical at the end")
    head, _, reason = text.partition(" (")
    if len(head.split(" ")) != 3 or "" in head.split(" "):
        raise ValueError("exactly three words must precede the parenthesis")
    reason_words = reason[:-1].split(" ")
    if not 3 <= len(reason_words) <= 7 or "" in reason_words:
        raise ValueError("parenthetical reason must hold 3-7 words")
    text.encode("ascii")  # plain ASCII keeps bytes equal to characters


def resolve_target(argv):
    if len(argv) > 1:
        given = Path(argv[1])
        if given.suffix == ".txt":
            return given
        return given / "entry.txt"
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return Path(env_dir) / "entry.txt"
    return Path("/output") / "entry.txt"


def main(argv=None):
    check_alert(ALERT)
    target = resolve_target(sys.argv if argv is None else argv)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ALERT + "\n", encoding="utf-8")
    written = target.read_text(encoding="utf-8")
    if written != ALERT + "\n":
        raise ValueError("read-back mismatch: entry.txt is not the alert")
    check_alert(written.rstrip("\n"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
