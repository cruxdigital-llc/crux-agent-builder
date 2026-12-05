# Status across workspaces

1. Run `python3 "${CLAUDE_PLUGIN_ROOT}/bin/cab.py" status <paths...>` on the folders the person
   named, or the current folder. A folder that is not itself a workspace is searched for every
   `_meta/workspace.md` below it.
2. Report one line per workspace: name, form, where it stands, and the next action from the
   output. Put stale and failed checks first: they are the ones blocking someone.
3. Report only what the command printed. Status is what is on disk; don't infer progress from
   anything else.
