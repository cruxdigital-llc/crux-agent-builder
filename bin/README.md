# Binaries

## `cab.py`

The Crux Agent Builder command line: one file, standard library only, Python 3.9 or newer.
The skills call it as `python3 "${CLAUDE_PLUGIN_ROOT}/bin/cab.py"`; from a clone, run
`python3 bin/cab.py`.

It reads workspace frontmatter with its own small subset: `key: value`, inline lists
(`[a, b]`), and one nested level (`shelves:` with indented `name: path` lines).

| Command | Does |
|---|---|
| `new <form> <path> [--name N] [--stages a,b,c] [--from-sources]` | Scaffold a workspace of one form into an empty folder: entry file, contracts, `_meta/workspace.md`, `_meta/decisions.md`, and the workspace's own `_tools/` (`links.py`, `index.py`, `verdict.py`, and the ICM license notice). Leaves `{placeholders}` for the build workflow to fill. |
| `adopt <form> <path> [--name N]` | Give an existing folder what a workspace needs (`_meta/workspace.md`, `_meta/decisions.md`, a `CLAUDE.md` pointer, `_tools/`) without touching anything already there. The restructure workflow runs it after the moves. |
| `lint [WORKSPACE] [--json]` | Check ICM's ten invariants and Crux's four rules. Exits 1 on any error. A rule broken on purpose (`Breaks invariant <n>: <why>` in the nearest `CONTEXT.md` or `AGENTS.md`) is reported as allowed. |
| `status [PATH ...] [--json]` | Per stage: empty, awaiting check, pass, fail with why, or stale. Per shelf: records counted by status. Then the next action. A path that isn't a workspace is searched for every `_meta/workspace.md` below it. |
| `verdict <STAGE> pass\|fail [--why T] [--by WHO]` | Write `output/check.md`: the verdict, a `checked:` hash of the output, who checked, and the date. A fail needs `--why`. |
| `stamp <SHELF> <slug>` | Copy a shelf's template into a new record. |
| `walk [WORKSPACE]` | Print the walk-test brief for a fresh agent, and the status it should report. |

## What lint checks

| Rule | Checks |
|---|---|
| 1 | A folder of notes states its job in a `CONTEXT.md` (warning) |
| 2 | `AGENTS.md` exists and is 60 lines or fewer; `CLAUDE.md` / `GEMINI.md` are one-line pointers |
| 3 | Stage folders are `NN_kebab-name`, with no duplicate numbers; gaps warn |
| 4 | Each stage has a `CONTEXT.md` with Inputs, Process, Outputs and Check, and an `output/` |
| 5 | No reference input points into an `output/`; `_shared/` holds no product |
| 6 | Check is not empty; `check.md` is readable; a later stage has no output while an earlier one hasn't passed; an unpinned pass warns |
| 7 | Entry, root context, contract and references fit the token budget (estimate); a missing `Do NOT load:` line warns |
| 8 | Every link, `@import` and input path resolves; every file opens with a `# ` heading |
| 9 | A generated `_index.md` matches what `_tools/index.py` would write |
| 10 | Each record on a shelf has every frontmatter key its template has |
| C1 | No file mentions the builder |
| C2 | `_meta/workspace.md` exists and names a known form |
| C3 | No `{placeholder}` is left (warning) |
| C5 | A stage's `Model:` line names a tier (small, medium, large), not a model; a missing line, missing why, or tier absent from `models:` warns; `models:` keys are tiers |

Files under a stage's `output/` are the run's product, so rules 1, 8 and C3 skip them.
