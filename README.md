# Crux Agent Builder

Crux Agent Builder helps Crux build **agents whose structure is a folder**. You describe a
process; it interviews you, picks a shape, scaffolds a workspace, and writes the contracts.
After that, one agent runs the work by reading a small, specific set of files at each step. The
numbered folders set the order, and every step ends at a check before the next one starts.

The method is ICM (Interpretable Context Methodology). This plugin adds what the method leaves
to the honor system: a linter for its rules, status read from disk across every workspace, and
a gate that stops an agent from starting stage N+1 until stage N has passed its check.

It is the agent-building companion to [GLaDOS](https://github.com/cruxdigital-llc/GLaDOS).
GLaDOS is how Crux builds software with agents. Crux Agent Builder is how Crux builds the agents.

What you get:

- **Five slash commands** for the whole job: `build`, `restructure`, `check`, `walk-test` and
  `status`, under `/crux-agent-builder:`.
- **A lint** (`cab lint`) for the parts of ICM's ten rules and Crux's four that a script can
  check. It covers contracts,
  input paths, a token budget per step, generated indexes, and records drifting from their
  template.
- **A stage gate.** A hook refuses a write into a stage's `output/` until the stage before has
  a passing check. A verdict is pinned to the output's content, so editing the output after
  the check closes the gate again.
- **Workspaces the client owns.** Nothing in a workspace refers back to this plugin. An agent
  built here runs as plain folders, with any agent that can read files, after Crux leaves.

## 60-second quickstart

You need Claude Code and Python 3.9 or newer on your PATH as `python3`.

Once the plugin is listed in the Crux marketplace (not yet), install it with:

```
/plugin marketplace add cruxdigital-llc/crux-marketplace
/plugin install crux-agent-builder@crux-marketplace
```

Then describe the process you want an agent for:

```
/crux-agent-builder:build our weekly client status report
```

The agent first asks whether this should be an agent at all: a process done twice belongs in a
saved prompt, and it will tell you so. If a workspace fits, it interviews you, picks one of
five forms, scaffolds it, fills the contracts from your answers, lints it clean, and has a
fresh agent with no memory walk it.

## What a workspace looks like

A pipeline, the most common form:

```
weekly-status/
├── README.md                  # for a person: this is an agent, open it in your harness
├── AGENTS.md                  # where am I, where do I go: routing only, under 60 lines
├── CLAUDE.md                  # one line: @AGENTS.md
├── CONTEXT.md                 # the pipeline in one screen
├── stages/
│   ├── 01_gather/
│   │   ├── CONTEXT.md         # the contract: Inputs, Process, Outputs, Check
│   │   └── output/            # this run's product, and check.md with the verdict
│   ├── 02_draft/
│   └── 03_review/
├── _shared/                   # stable reference: voice, rules, schemas
├── _templates/                # new work starts as a copy
├── _tools/                    # links.py, index.py, verdict.py: the workspace's own scripts
├── _meta/
│   ├── workspace.md           # form, token budget, shelves
│   └── decisions.md           # why it is shaped this way
└── setup/questionnaire.md     # configures _shared/ once
```

Status is whatever is on disk. A stage is done when its `output/` holds an artifact and
`output/check.md` starts with `pass`.

## Commands

| Command | Does |
|---|---|
| `/crux-agent-builder:build` | Interview, pick a form, scaffold, write contracts, lint, walk test |
| `/crux-agent-builder:restructure` | Turn an existing folder, repo or vault into a workspace, with `git mv`, an approval gate, and every referrer found first |
| `/crux-agent-builder:check` | Lint a workspace and explain the findings, or run one stage's check (person, script or small model) and record its verdict |
| `/crux-agent-builder:walk-test` | A fresh agent with no memory orients from the files and states status; scored against disk |
| `/crux-agent-builder:status` | Where every workspace under a folder stands, and the next action for each |

The deterministic parts are one standard-library Python file, `bin/cab.py`. The skills call it,
and you can too. See [bin/README.md](bin/README.md).

## The forms

| Form | Unit | Use when |
|---|---|---|
| Pipeline | a run | the same steps repeat, with a deliverable each time |
| Record library | a record with a status line | things accumulate: clients, deals, sessions |
| Knowledge bundle | linked notes | the knowledge is the product; `--from-sources` checks every quote word for word |
| Context map | org nodes | mapping a company: teams, processes, data; high value plus high pain marks a pilot |
| System map | a tree's nouns and verbs | a codebase or vault later agents will edit |

## Rules

ICM's ten invariants are in [references/icm/method.md](references/icm/method.md). Crux adds five,
in [references/crux.md](references/crux.md):

- **C1.** The workspace never depends on the builder.
- **C2.** The workspace declares itself in `_meta/workspace.md`.
- **C3.** No template text ships.
- **C4.** Every check leaves its verdict on disk, a person's included.
- **C5.** Every stage names the model tier it needs (`Model: small|medium|large - <why>`);
  `_meta/workspace.md` can map each tier to a concrete model, so the running agent hands
  cheap stages to cheap models.

Lint can't judge "one home per fact", "exactly one check", or whether a person really made a
check they're recorded as making. The walk test and the person doing the hand-over cover those.

Break any rule on purpose by writing `Breaks invariant <n>: <why>` in the nearest `CONTEXT.md`.
Lint then reports the finding as allowed instead of failing.

## What it does and doesn't do

- The gate is a guardrail, not security. A shell redirect writes without passing through it,
  so `cab lint` checks the same rule as a backstop. The gate only acts inside a folder with
  `_meta/workspace.md`; everywhere else it is silent, and if it fails it lets the write through.
- The token budget is an estimate (about four characters a token); the standard library has no
  tokenizer.
- It builds and checks agents. It doesn't run them: the workspace's own `AGENTS.md` does that,
  in whatever agent the owner uses.
- ICM is for sequential, checked, repeatable work. Real-time multi-agent systems,
  high-concurrency serving and automated branching mid-run need framework code.

## Credits

The method is ICM: Van Clief & McDermott, arXiv:2603.16021. The ICM reference files, templates
and workspace scripts in `references/icm/`, `templates/icm/` and `templates/_tools/` started as copies
of [RinDig/icm-architect](https://github.com/RinDig/icm-architect) under the MIT License,
Copyright (c) 2026 Jake Van Clief, and Crux changes them as needed. The license notice
goes into every workspace with the scripts (`_tools/LICENSE-ICM`). See [references/icm/README.md](references/icm/README.md).

## Learn more

- [bin/README.md](bin/README.md): the `cab` command line
- [hooks/README.md](hooks/README.md): the stage gate
- [docs/decisions.md](docs/decisions.md): why it is built this way
- Tests: `python3 tests/run_tests.py`
