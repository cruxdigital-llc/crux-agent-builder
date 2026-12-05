# Crux rules - what Crux adds to the method

ICM (in `references/icm/`) is the method. These are the rules Crux adds on top, because Crux
builds agents that other people own and run. `cab lint` checks each one it can.

## C1. The workspace never depends on the builder

An agent built here runs as plain folders after the builder is gone: no plugin, no `cab`, no
plugin paths. A step that is code names a script in the workspace's own `_tools/`. The
builder builds and checks; it never runs the agent. Lint fails any file that mentions the
plugin, `cab.py` or a plugin path.

Why: Crux hands capabilities over. A client whose agent needs our tooling installed does not
own their agent.

## C2. The workspace declares itself

`_meta/workspace.md` names the form, the per-step token budget (default 8,000) and each shelf
with the template its records copy. It is plain markdown that means something without the
builder. The write gate acts only in a workspace that has one.

## C3. No template text ships

Every `{placeholder}` the scaffold left is filled or removed before hand-over. Where the person
had no material for it, the open item is named in the hand-over, not left in the file.

## C4. Every check leaves its verdict on disk, a person's included

ICM lets a person's check leave no file. Crux records it anyway, with the workspace's own
`_tools/verdict.py`: `output/check.md`, first line
`pass` or `fail: <why>`, with who checked and when. A `checked: <hash>` line pins the
verdict to the output it saw, so an edit after the check shows as stale and closes the gate
again. Without a verdict on disk, status is a guess and the gate has nothing to read.

## What the interview adds

Beyond ICM's questions, ask (only where the conversation hasn't answered):

- **Who owns it after hand-over?** A named team or person, and whether they will edit the
  reference material themselves. If nobody, say that's a risk.
- **Which model runs it, and what does a run cost?** Tokens per stage are bounded by the
  budget; estimate a run's cost and say it. Model and token cost is a real project cost.
- **How sensitive is the data?** Anything that must not leave the client's environment
  decides where the workspace lives and which checks may be a model.
- **Is this a prototype or production?** A prototype can leave checks to a person
  throughout; production work should script every check that can be scripted.

## The ladder still applies

Don't build a workspace for something done twice. Chat, then a saved prompt or skill, then
folders and one agent. Telling a person their process fits in a prompt is a good outcome.

## Where ICM loses

Real-time multi-agent collaboration, high-concurrency serving, and automated branching mid-run
need framework code. Say so when the interview points there, instead of forcing a workspace.
