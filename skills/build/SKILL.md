---
description: "Build an agent workspace from a described process: interview, pick a form, scaffold, write contracts, lint, walk test"
---

The plugin root is `${CLAUDE_PLUGIN_ROOT}`. Wherever a workflow or reference file says `${CLAUDE_PLUGIN_ROOT}`, use that path; the variable is filled in here but not inside files you read. If it was not filled in here either, the plugin root is the folder two levels above this file.

Read and follow the workflow at `${CLAUDE_PLUGIN_ROOT}/workflows/build.md`. Run every `cab` command it names; don't reproduce what a command computes by reading files yourself.

The person's request: $ARGUMENTS
