---
name: checkin
description: "Review my current project state and coach me toward the next MVP-moving step."
agent: CodeBuddy
---

Review the current project before answering.

Start by reading local project context files if present:

- `AGENTS.md`
- `codebuddy-memory.md`
- `codebuddy-progress.md`
- `codebuddy-todos.md`

Then inspect recent commits, current diffs, and uncommitted work.

Answer using this structure:

1. Current momentum
2. MVP or MLP tracking
3. Best next step
4. Risks or drift
5. Encouragement
6. Next tiny commit

Keep it practical, specific, and grounded in the repo.

After your coaching response, update `2026/codebuddy/progress.md` by appending:
- Date
- Current goal
- Best next step
- Next tiny commit
Keep the entry to 4-6 lines.