---
description: List The Architect skills or show details for a specific skill
argument-hint: [skill-name]
allowed-tools: Read, Bash(python:*)
---

# /architect

Help the user navigate The Architect skills.

## If no skill name is provided

Read @README.md and every @skills/*/SKILL.md file. Produce a grouped summary of all available skills using the categories from @README.md:

- Core Business Skills
- Content Creation Skills
- Business Operations Skills
- Document & Spreadsheet Skills
- Meta Skill

For each skill, include:
- Skill name
- Version from frontmatter
- One-line purpose
- Key trigger phrases from the `description` frontmatter
- Link to `skills/<name>/README.md`

## If a skill name is provided ($1)

Look for `skills/$1/SKILL.md` and `skills/$1/README.md`.

- If found, read both files and summarize the skill's purpose, capabilities, process, trigger phrases, Python scripts, and a quick-start example.
- If not found, list all available skill directories and suggest the closest match.

## Examples

- `/architect` — show all skills
- `/architect spreadsheet-assistant` — show details for the Spreadsheet Assistant skill
- `/architect invoice-generator` — show details for the Invoice Generator skill
