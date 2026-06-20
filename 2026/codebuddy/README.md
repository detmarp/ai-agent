# CodeBuddy

CodeBuddy is a user-level custom agent for weekend-project coaching.

## MVP

CodeBuddy v0 is done when it can:

1. read a project's `codebuddy-memory.md`, `codebuddy-progress.md`, and `codebuddy-todos.md`,
2. inspect recent commits, diffs, and working tree state,
3. answer `/checkin` with a useful MVP-focused coaching response,
4. help refine its own files and project notes.

## Files

- `codebuddy.agent.md` defines the custom agent persona and workflow.
- `checkin.prompt.md` provides the recurring project check-in prompt.

The live copies also exist in the VS Code user prompts folder so the agent is available across workspaces.
