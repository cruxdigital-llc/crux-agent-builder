# ICM - vendored upstream material

These files started as copies of [RinDig/icm-architect](https://github.com/RinDig/icm-architect)
at commit `8bc2f5610d3843b3ffa31a142effe6b6337fef3c` (2026-10-23), MIT License, Copyright (c)
2026 Jake Van Clief. The license is in [LICENSE](LICENSE).

| File | Upstream path |
|---|---|
| `method.md` | `SKILL.md` (kept as reference; its relative links point at upstream's layout) |
| `core.md`, `forms.md`, `system-map.md`, `bundle-from-sources.md` | `references/` |
| `../../templates/icm/*` | `assets/templates/` |
| `../../templates/_tools/*.py` | `scripts/` |

The method itself is from the paper the upstream skill cites: Van Clief & McDermott,
*Interpretable Context Methodology*, arXiv:2603.16021.

## Changing them

We own our copies and change them as Crux needs; `git log` on a file shows what we changed.
The one rule the MIT License sets: its notice goes with every copy. `LICENSE` here covers this
folder and `templates/icm/`; `templates/_tools/LICENSE-ICM` covers the scripts and the templates a
workspace starts from, and is copied into every workspace's `_tools/`. Don't remove either.

Pulling a later upstream version is optional: compare it with ours and take what's useful.

Changes so far:

| File | Change |
|---|---|
| `templates/_tools/index.py`, `viz.py` | Write files with `open(..., newline=)` so they run on Python 3.9 |
| `core.md`, `templates/icm/stage-CONTEXT.md` | Contracts carry a `Model: <tier> - <why>` line (Crux rule C5) |
| `templates/icm/entry.md` | A "Which model runs a stage" section routing the running agent to each stage's tier |
