# Build an agent workspace

Turn a process someone describes into an agent workspace: a folder where the structure does
the orchestration, one agent reads a small set of files per step, and every step ends at a
check. The method is ICM (Interpretable Context Methodology); Crux's additions are in
`${CLAUDE_PLUGIN_ROOT}/references/crux.md`. Read that file now. Read the others below only at
the step that names them.

`cab` below means `python3 "${CLAUDE_PLUGIN_ROOT}/bin/cab.py"` (`python` where that is the name).

Never write inside `${CLAUDE_PLUGIN_ROOT}`: it is the installed plugin, shared by every project. Read from it; write only in the workspace.

## 1. Decide whether this should be a workspace at all

Ask what the work is and how often it has run. Then place it on the ladder:

| Rung | When |
|---|---|
| Chat | it has run once or twice, or every run is different |
| A saved prompt or skill | it repeats, but one prompt carries the whole job |
| A workspace | it repeats, has stages a person pauses between, and has reference material that stays the same every run |

If it belongs on a lower rung, say so, give the prompt or skill instead, and stop. That is a
successful outcome, not a failure. Climb only when the rung below is genuinely repeating.

## 2. Interview

Ask a few questions at a time; their pauses become stage boundaries, their "I always check X
before Y" becomes a check, their "it always has to follow Z" becomes reference material.

- What is the repeating unit (an episode, a client, a report, a claim)?
- Walk me through one run, start to finish. Where do you stop and check before continuing?
- What stays the same every run, and what is new every run?
- What does done look like: what leaves the workspace?
- Who else touches it, and what do they need to find without asking?
- The Crux questions in `references/crux.md` (who owns it after handoff, which model runs it
  and at what cost per run, how sensitive the data is).

Ask only what the conversation has not already answered. If the person wants to move fast,
state your assumptions in one short block and continue.

## 3. Pick the form

Read `${CLAUDE_PLUGIN_ROOT}/references/icm/forms.md`. Choose one of: pipeline, record-library,
knowledge-bundle (add `--from-sources` when quotes must stay verbatim), context-map,
system-map. For a system map also read `references/icm/system-map.md`; for a bundle from
sources, `references/icm/bundle-from-sources.md`. Say which form and why in one sentence.

## 4. Scaffold the smallest structure that carries the work

Agree the folder with the person, then:

```
cab new <form> <path> --name "<name>" [--stages research,draft,review]
```

Stages are only the ones the person actually pauses between. Three real stages beat seven
imagined ones. Never create folders for stages that do not exist yet.

## 5. Write the contracts

Read `${CLAUDE_PLUGIN_ROOT}/references/icm/core.md` (contract format, layers, naming). Then fill
every `{placeholder}` the scaffold left:

- `AGENTS.md`: identity and routing only, under 60 lines.
- `README.md`: for a person who finds the folder. Fill its one sentence; it points at
  `AGENTS.md` and never repeats the routing.
- Root `CONTEXT.md`: the flow in one screen.
- One `CONTEXT.md` per working folder: a `Model: <tier> - <why>` line under the title, Inputs
  as exact backticked paths split working and reference, a `Do NOT load:` line, short numbered
  Process, Outputs, and exactly one Check. Pick the tier per Crux rule C5: the smallest that
  does the work well, given how strong the check is.
- `_meta/workspace.md`: add `models:` (one `  <tier>: <model>` line per tier the stages use)
  only when the person has named the models the client runs. Don't fill it with your own
  defaults; the tiers alone still steer the running agent.
- Every Check says who or what checks and records the verdict with the workspace's own
  `python _tools/verdict.py <stage> pass|fail [--why ...] --by <who>`, which writes
  `output/check.md`. A person's check records it too (Crux rule C4). Don't write another
  verdict script: `cab new` already put this one in `_tools/`.
- Reference material goes in `_shared/` or the stage's `references/`, written from what the
  person gave you, never invented. Where you lack it, leave a stub and list it as an open item.
- `_meta/decisions.md`: one row per choice that shaped the workspace.

Nothing in the workspace may mention this plugin, `cab`, or a plugin path (Crux rule C1): it
must run as plain folders after the builder is gone. A step that is code names a script in
the workspace's own `_tools/`.

## 6. Lint until clean

```
cab lint <path>
```

Fix every error. A warning you keep on purpose gets a line in the nearest `CONTEXT.md`:
`Breaks invariant <n>: <why>`. Never silence a rule without the why.

## 7. Walk test

Follow `${CLAUDE_PLUGIN_ROOT}/workflows/walk-test.md`. If it fails, fix the structure (move or
split files), not by adding explanation, and walk again.

## 8. Hand over

Report in plain words: the form and why, the tree, each stage and its check, the open items
(missing reference material, checks that need a named person), and the lint and walk-test
results. Show `cab status <path>` output. Do not commit or push unless the person asks.
