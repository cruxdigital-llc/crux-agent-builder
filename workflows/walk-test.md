# Walk test

Does a fresh agent, with no memory, find its way around the workspace from the files alone?
This is the workspace's acceptance test: if a fresh agent can't orient, neither can the agent
that will run it, or the client's team after Crux leaves.

1. Run `python3 "${CLAUDE_PLUGIN_ROOT}/bin/cab.py" walk <path>`. It prints a `brief` and the
   `expected_status` computed from disk.
2. Spawn one fresh subagent (general-purpose). Its prompt is the `brief`, verbatim, and nothing
   else: no summary of the workspace, no hints, nothing from this conversation. It must not
   see `expected_status`.
3. Score its JSON answer:

   | Check | Pass when |
   |---|---|
   | Orientation | it answered `where` and `start` correctly within AGENTS.md plus at most two more reads |
   | Status | its status matches `expected_status` for every stage and shelf |
   | One home per fact | `duplicates` is empty, or each one it names is real and you fix it |
   | Catalog holds no content | `routing_with_content` is empty, or each one it names is real and you fix it |

4. Write `_meta/walk-test.md`: a `# Walk test` heading, the date, pass or fail per row, and for
   each fail what the agent got wrong and what you changed. Don't name this plugin or its
   tools in it.
5. On any fail, fix the structure (move, split, route), not by adding explanation, and walk
   again with a new fresh subagent. Stop after three walks and report what still fails.
