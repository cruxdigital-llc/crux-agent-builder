# Restructure a folder into an agent workspace

Take an existing folder, repo or vault and give it workspace structure without losing
anything or breaking anything that points at it. Read
`${CLAUDE_PLUGIN_ROOT}/references/crux.md` now; read `references/icm/forms.md` at step 2.

`cab` below means `python3 "${CLAUDE_PLUGIN_ROOT}/bin/cab.py"`.

Never write inside `${CLAUDE_PLUGIN_ROOT}`: it is the installed plugin, shared by every project. Read from it; write only in the workspace.

## 0. Make it reversible

The folder must be in git with a clean working tree (`git status`). If it is not tracked, or has
uncommitted changes, stop and ask the person to commit or back it up. Every move below uses
`git mv`, so the whole restructure is one reviewable diff.

## 1. Inventory, touching nothing

List the tree. For each area note what it is, when it was last changed (`git log -1`), and what
refers to it. Do not move, rename or delete anything in this step.

## 2. Find the form already hiding in it

Read `${CLAUDE_PLUGIN_ROOT}/references/icm/forms.md`. Ask (or infer, then confirm): what is the
repeating unit, where does work enter and leave? Extract the pipeline, library or map that grew
without a skeleton; don't replace it with a new one.

## 3. Classify every file

Catalog (routing), contract (how a step works), factory (stable reference, to `_shared/`),
product (run output, to a stage's `output/` or a record), or dead (to `_archive/`, never
deleted, and only once step 4 finds nothing depends on it).

## 4. Find what points at each file

Links inside the tree, `../` paths, symlinks, and consumers outside it: other repos, configs,
scheduled jobs, agent configs with hard-coded paths. Nothing in the tree names the outside
ones, so ask the person. A file with a live referrer stays put, or moves only with every
referrer updated in the same change.

## 5. Propose, then wait for approval

Show the target tree and a migration table: old path, new path, role, referrers found. List
every case-folded collision (renaming to `CONTEXT.md` over an existing `context.md` silently
overwrites on macOS and Windows). Do not move anything until the person approves.

## 6. Migrate

`git mv` each file to its new home. Then run `cab adopt <form> <path> --name "<name>"`: it adds
`_meta/workspace.md`, `_meta/decisions.md`, a `README.md` if there is none, a `CLAUDE.md` pointer and the workspace's own
`_tools/` (`links.py`, `index.py`, `verdict.py` and the license notice that must go with them),
and touches nothing that already exists. Add `shelves:` to `_meta/workspace.md` by hand if the
form has any, and `models:` if the person has named the models the client runs. If the folder already had a `README.md`, adopt leaves it alone: add a short "Running it"
section saying it is an agent and to open it in a harness that reads `AGENTS.md`. Then write
`AGENTS.md` and a contract per working folder, as in the build
workflow's step 5.
Dedupe toward one home per fact, leaving a link where a copy was.

## 7. Lint and walk

`cab lint <path>` until it has no errors, then follow
`${CLAUDE_PLUGIN_ROOT}/workflows/walk-test.md`. Report what moved, what was held because
something points at it, and the open items. Do not commit unless the person asks.
