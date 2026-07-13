import os
import re

# Common directories where skills might live
SKILL_DIRS = [
    ('.agents/skills/', 'VS Code Copilot agent skills'),
    ('.github/skills/', 'GitHub Copilot agent skills'),
    ('.claude/skills/', 'Claude Code agent skills'),
    ('.cursor/skills/', 'Cursor agent skills'),
    ('.windsurf/skills/', 'Windsurf agent skills'),
]

def list_skills():
    """Find all SKILL.md files in common skill directories and display their names and descriptions."""
    script_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.abspath(os.path.join(script_dir, '..', '..', '..'))

    all_skills = []
    dirs_checked = []
    dirs_with_skills = []

    for rel_path, description in SKILL_DIRS:
        full_path = os.path.join(project_root, rel_path)
        dirs_checked.append((rel_path, os.path.isdir(full_path)))

        if not os.path.isdir(full_path):
            continue

        for entry in sorted(os.listdir(full_path)):
            skill_path = os.path.join(full_path, entry)
            skill_md = os.path.join(skill_path, 'SKILL.md')

            if os.path.isdir(skill_path) and os.path.isfile(skill_md):
                with open(skill_md, 'r', encoding='utf-8') as f:
                    content = f.read()

                # Extract YAML frontmatter (between --- delimiters)
                match = re.search(r'^---\s*\n(.*?)\n---', content, re.DOTALL)
                if match:
                    frontmatter = match.group(1)
                    name_match = re.search(r'name:\s*(.+)', frontmatter)
                    desc_match = re.search(r'description:\s*["\']?(.+?)["\']?\s*$', frontmatter, re.MULTILINE)

                    name = name_match.group(1).strip() if name_match else entry
                    description_text = desc_match.group(1).strip() if desc_match else 'No description provided.'

                    all_skills.append({
                        'name': name,
                        'description': description_text,
                        'path': os.path.join(rel_path, entry),
                        'dir_label': rel_path.rstrip('/'),
                    })
                    if rel_path not in dirs_with_skills:
                        dirs_with_skills.append(rel_path)

    # Print results
    print("\n" + "=" * 70)
    print("  MY SKILLS - Custom Skills Discovery")
    print("=" * 70)

    print("\n🤖 Preferred Models:")
    print("Tier 1: deepseek/deepseek-v4-pro - ~$1/hour")
    print("Tier 2: anthropic/claude-sonnet-4.6 - ~$10/hour")

    print("\n🔍 Skill directories with actual skills:")
    if dirs_with_skills:
        for rel_path in dirs_with_skills:
            display_path = "'" + rel_path.rstrip('/') + "'"
            print(f"   {display_path:<27} ✅ HAS SKILLS")

    print("\n❌ Directories without skills:")
    for rel_path, exists in dirs_checked:
        if rel_path not in dirs_with_skills:
            display_path = "'" + rel_path.rstrip('/') + "'"
            status = "exists but empty" if exists else "not found"
            print(f"   {display_path:<27} {status}")

    if all_skills:
        print(f"\n📋 Available Skills ({len(all_skills)}):")
        for skill in all_skills:
            # Truncate description if too long
            desc = skill['description'][:80] + "..." if len(skill['description']) > 80 else skill['description']
            print(f"   • {skill['name']}: {desc}")
    else:
        print("\n❌ No custom skills found in any directories.")

    print("=" * 70 + "\n")

if __name__ == '__main__':
    list_skills()
