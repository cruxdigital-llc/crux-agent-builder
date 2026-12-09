# Check a workspace, or run one stage's check

Two jobs, picked by what the person asked for. `cab` below means
`python3 "${CLAUDE_PLUGIN_ROOT}/bin/cab.py"`. Record verdicts with the workspace's own
`python _tools/verdict.py`, run from the workspace root, as its contracts say; use
`cab verdict` (same arguments) only in a workspace that has no `_tools/verdict.py`.

Never write inside `${CLAUDE_PLUGIN_ROOT}`: it is the installed plugin, shared by every project. Read from it; write only in the workspace.

## A. Check the workspace's structure

1. Run `cab lint <path>` and `cab status <path>`.
2. Explain the result in plain words, errors first. For each error say what is wrong, why the
   rule exists (one clause), and the smallest fix.
3. Offer to fix structural errors (contracts, links, indexes, entry file). Never edit a
   stage's `output/` to make lint pass: output is the run's product, and changing it
   unchecked is exactly what the gate exists to stop.
4. After fixing, run `cab lint` again and show it clean, or say what is left and why.

## B. Run one stage's check

The stage's `CONTEXT.md` names exactly one check under `## Check`. Do that check, and only it:

- **A person**: show them the output and the check as written, ask for their verdict, and record
  it: `python _tools/verdict.py <stage> pass --by "<their name>"`, or `fail --why "<their words>"`. Never
  record a person's verdict they did not give.
- **A script**: run the command the contract names, from the workspace root. Record `pass` or
  `fail --why` from its result, `--by "script <command>"`.
- **A small model**: spawn a fresh subagent on the model `_meta/workspace.md` maps to `small`
  under `models:` (the smallest available, Haiku in Claude Code, when it maps none) whose prompt
  is only the check's text and the output files, asking for `pass` or `fail: <why>` on the first line.
  Record what it returned, `--by "model <name>"`. Don't check it yourself: the author of
  the output is not its checker.

The verdict script pins the verdict to the output's content hash, so an edit after the check
makes the stage stale and the next stage's gate closes again. A `fail` stops the run: say what
to fix, and do not start the next stage.
