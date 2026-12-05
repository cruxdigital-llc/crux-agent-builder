# Decisions

| Date | Decision | Why |
|---|---|---|
| 2026-12-05 | A separate plugin, not part of GLaDOS | GLaDOS builds software with agents; this builds agents. Different users and different outputs; shared conventions keep them one suite. |
| 2026-12-05 | Follow GLaDOS's layout: thin `skills/*/SKILL.md` pointers to workflow files, one stdlib Python CLI in `bin/`, `hooks/` with a README, `tests/run_tests.py`, the same CI and version-bump check | Consistent tool suite across Crux plugins. |
| 2026-12-05 | No compiler; workflows are read live from `workflows/` | ICM's strength is that the folders are read at run time. A build step would add GLaDOS's reinstall cost without a manifest to compile against. |
| 2026-12-05 | Vendor ICM's references, templates and scripts under MIT and evolve our copies as needed; no rewrite | Fastest path; MIT allows it. The obligation is that the notice travels with every copy, including the scripts placed in client workspaces (`_tools/LICENSE-ICM`). |
| 2026-12-05 | Crux rule C1: workspaces never reference the builder | Crux hands capabilities over; an agent that needs our tooling installed isn't the client's. |
| 2026-12-05 | Crux rule C4: a person's check also writes `check.md` | ICM lets a person's check leave no file, which makes status a guess and leaves the gate nothing to read. |
| 2026-12-05 | Pin verdicts to a content hash, not file times | Clones reset modification times; a hash with normalized line endings agrees on every machine. |
| 2026-12-05 | The gate only acts inside a folder with `_meta/workspace.md`, and fails open | It runs on every write in every session of everyone who installs the plugin; it must cost unrelated work nothing and never wedge a session. Lint is the backstop. |
| 2026-12-05 | Python 3.9 floor for `cab.py` and the gate, though GLaDOS's floor is 3.10 | macOS's `/usr/bin/python3` is 3.9, and a hook that crashes on it lets every write through unchecked. Our copies of the ICM workspace scripts were patched to run on 3.9 too. |
| 2026-12-05 | The token budget is a four-characters-a-token estimate | No tokenizer in the standard library; a dependency isn't worth it for a budget check. Labelled as an estimate everywhere it prints. |
| 2026-12-05 | `walk` only prints the brief and the expected status; a skill spawns the fresh agent | Orienting cold needs a model. Keeping it out of the CLI keeps the CLI deterministic and the test honest. |
