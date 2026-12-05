# The stage gate

ICM says nothing moves to the next stage until the last one's check passes. An agent keeps
that promise most of the time. `gate.py` is the mechanical backstop: a Claude Code
`PreToolUse` hook, registered by `hooks.json` when the plugin is installed.

## What it does

On every Write, Edit, MultiEdit or NotebookEdit, it looks at the file being written. It acts
only when the file is under a `NN_name/output/` folder **and** an ancestor folder holds
`_meta/workspace.md`. Then it finds the stage before (the sibling with the next lower number),
and denies the write unless that stage:

1. holds an artifact in its `output/` (`check.md`, `.gitkeep` and dotfiles don't count),
2. has `output/check.md` whose first line is `pass`, and
3. if `check.md` has a `checked: <hash>` line, still matches that hash. Editing the output
   after the check makes it stale.

The deny message names the stage, its state, and what to do. The agent sees it as the reason
the write was refused.

It never gates the first stage, contracts, references or anything outside `output/`.

## What it doesn't do

- **It is not security.** A shell redirect (`echo x > stages/02_draft/output/f`) writes without
  passing through it. `cab lint` checks the same rule over what is on disk, so run it in CI or
  before hand-over.
- **It trusts `check.md`.** An agent can write `pass` into the previous stage's `check.md`
  itself, and the gate opens. The `by:` line says who checked; whoever hands over the workspace
  confirms a person's verdict was really theirs.
- **It never blocks on its own failure.** Bad input, a missing file or a bug lets the write
  through, with a system message saying the gate was skipped.
- **It is silent everywhere else.** Outside a marked workspace it prints nothing, so it costs
  other sessions nothing.

## Python

The hook runs `python3`. On macOS that may be the system's Python 3.9; the gate supports 3.9 and
newer. If no `python3` is on the PATH, Claude Code treats the hook as a non-blocking error and
the write goes through. Lint still catches it.
