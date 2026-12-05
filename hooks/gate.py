#!/usr/bin/env python3
"""PreToolUse gate: refuse a write into stage N's output/ until stage N-1 has passed its check.

Claude Code sends the tool call as JSON on stdin. This acts only when all of these hold:
  - the tool writes a file (Write, Edit, MultiEdit, NotebookEdit);
  - the file sits under some `NN_name/output/` folder;
  - an ancestor folder holds `_meta/workspace.md` (a workspace this plugin manages).
Anywhere else it prints nothing and exits 0, so ordinary sessions never notice it.

The previous stage passes when its output/ holds an artifact and output/check.md starts
with `pass`; a `checked: <hash>` line in it must still match the output's content.

It fails open: any error of its own allows the write and says why in a system message.
It is a guardrail, not security: a shell redirect writes without passing through it, which
is why `cab lint` checks the same rule.
"""
from __future__ import annotations

import json
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "bin"))

WRITE_TOOLS = {"Write", "Edit", "MultiEdit", "NotebookEdit"}


def decide(payload: dict) -> dict | None:
    if payload.get("tool_name") not in WRITE_TOOLS:
        return None
    ti = payload.get("tool_input") or {}
    raw = ti.get("file_path") or ti.get("notebook_path")
    if not raw:
        return None
    import cab  # deferred so a non-write call never pays for the import

    path = Path(raw)
    if not path.is_absolute():
        path = Path(payload.get("cwd") or os.getcwd()) / path
    path = Path(os.path.abspath(path))

    stage = None
    for p in path.parents:
        if p.name == "output" and cab.STAGE_RE.match(p.parent.name):
            stage = p.parent
            break
    if stage is None:
        return None
    if cab.find_marked_root(stage) is None:
        return None

    siblings = sorted(c for c in stage.parent.iterdir() if c.is_dir() and cab.STAGE_RE.match(c.name))
    earlier = [s for s in siblings if s.name < stage.name]
    if not earlier:
        return None
    prev = earlier[-1]
    v = cab.verdict(prev)
    if cab.passed(v):
        return None
    reason = (
        f"Blocked: {stage.name} cannot start until {prev.name} passes its check "
        f"({cab.describe(v)}). Nothing moves to the next stage until the last one's check passes. "
        f"Run the check named in {prev.name}/CONTEXT.md under `## Check`, and record its verdict in "
        f"{prev.name}/output/check.md (first line `pass` or `fail: <why>`)."
    )
    return {
        "hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "permissionDecision": "deny",
            "permissionDecisionReason": reason,
        },
        "systemMessage": reason,
    }


def main() -> int:
    try:
        payload = json.load(sys.stdin)
        result = decide(payload)
        if result:
            print(json.dumps(result))
    except Exception as e:  # fail open: a broken guard must never wedge a session
        print(json.dumps({"systemMessage": f"crux-agent-builder gate skipped (internal error: {e})"}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
