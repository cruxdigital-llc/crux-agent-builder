# {Workspace name}

{One sentence for a person: what this agent does, for whom, and what leaves it.}

This folder is an agent. There is nothing to install or deploy: the folders and markdown
files are the program, and any coding agent that can read files runs it.

## Running it

Open this folder in an agent harness and start a session here:

- Claude Code reads `CLAUDE.md`, which points it to `AGENTS.md`.
- Codex, Cursor and most other agents read `AGENTS.md` directly.
- Anything else: tell it "Read AGENTS.md first."

Then ask for what you want, such as "start a new run" or "what's the status?", and the agent
takes it from there. The scripts in `_tools/` need Python 3.9 or later and nothing else.

## Finding your way

[AGENTS.md](AGENTS.md) is the map; every folder's `CONTEXT.md` states that folder's one job.
`_meta/workspace.md` holds the settings (including which model each step runs on) and
`_meta/decisions.md` says why the workspace is shaped the way it is. To change how it
works, edit those files and the reference material they point at, not past outputs.
