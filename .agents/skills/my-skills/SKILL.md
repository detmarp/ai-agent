---
name: my-skills
description: "Automatically discovers and lists all custom skills available in this VS Code workspace."
user-invocable: true
---

# My Skills

This skill automatically discovers and displays all custom skills available in your workspace.

## What it does

When invoked, it scans common skill directories (`.agents/skills/`, `.github/skills/`, `.claude/skills/`, `.cursor/skills/`, `.windsurf/skills/`) and lists every skill with:
- **Name** - The skill's display name
- **Description** - What the skill does
- **Location** - Where the skill files are stored

## How to use

Simply ask me to "list my skills" or "show available skills" and I'll run this skill for you.

## Example

```
> "What skills do I have available?"
> "List my custom skills"
> "Show me what skills are in this workspace"
```

## Implementation

The skill uses a single Python script (`main.py`) with zero dependencies:
1. Scans common skill directories (`.agents/skills/`, `.github/skills/`, `.claude/skills/`, `.cursor/skills/`, `.windsurf/skills/`)
2. Parses YAML frontmatter from each `SKILL.md` to extract name and description
3. Displays a formatted list of all found skills, plus preferred model info