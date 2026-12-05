#!/usr/bin/env python3
"""Record a stage's check: write output/check.md for one stage. Standard library only, Python 3.9+.

    python _tools/verdict.py STAGE pass|fail [--why TEXT] --by WHO

STAGE is a stage folder (`stages/02_draft`). The first line of check.md is `pass` or
`fail: <why>`; the next stage reads it before starting. The `checked:` line is a content hash
of everything in the stage's output/ (line endings normalized) at the moment of the check, so
an edit after the check shows: the verdict no longer matches and the stage must be checked
again. A fail needs --why. --by says who or what checked: a person's name, a script, a model.
"""
import argparse
import datetime
import hashlib
import os
import sys
from pathlib import Path

NOT_ARTIFACTS = {"check.md", ".gitkeep", ".keep", ".DS_Store", "Thumbs.db"}


def artifacts(output):
    out = []
    for dirpath, dirnames, filenames in os.walk(output):
        dirnames[:] = [d for d in dirnames if not d.startswith(".")]
        for name in filenames:
            if name in NOT_ARTIFACTS or name.startswith("."):
                continue
            out.append(Path(dirpath) / name)
    return sorted(out)


def output_hash(output):
    h = hashlib.sha256()
    for f in artifacts(output):
        h.update(f.relative_to(output).as_posix().encode() + b"\0")
        h.update(f.read_bytes().replace(b"\r\n", b"\n") + b"\0")
    return h.hexdigest()[:12]


def main():
    p = argparse.ArgumentParser(description="Record a stage's check in output/check.md.")
    p.add_argument("stage")
    p.add_argument("result", choices=("pass", "fail"))
    p.add_argument("--why")
    p.add_argument("--by", required=True, help="who or what checked: a name, a script, a model")
    a = p.parse_args()
    output = Path(a.stage) / "output"
    if not output.is_dir() or not artifacts(output):
        sys.exit(f"{a.stage}/output holds nothing to check")
    if a.result == "fail" and not a.why:
        sys.exit("a fail needs --why: the next person reads it to know what to fix")
    first = "pass" if a.result == "pass" else f"fail: {a.why}"
    lines = [first, f"checked: {output_hash(output)}  (content hash of this output/ when it was checked)",
             f"by: {a.by}", f"date: {datetime.date.today().isoformat()}"]
    if a.result == "pass" and a.why:
        lines += ["", a.why]
    with open(output / "check.md", "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(lines) + "\n")
    print(f"{Path(a.stage).name}: {first}")


if __name__ == "__main__":
    main()
