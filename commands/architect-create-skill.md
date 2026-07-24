---
description: Create a new skill for The Architect using the skill generator
argument-hint: [skill-name]
allowed-tools: Read, Write, Bash(python:*)
---

# /architect-create-skill

Create a new skill in The Architect using the existing `SkillGenerator`.

## Steps

1. Determine the skill name.
   - If `$1` is provided, use it.
   - If not, ask the user for a short, kebab-case name (e.g., `proposal-reviewer`).

2. Ask the user for:
   - A one-line description
   - 3–6 trigger phrases (what the user might say to invoke this skill)
   - A `SkillType` from: `UTILITY`, `DOMAIN`, `WORKFLOW`, `CONTENT`, `ANALYSIS`, `COMMUNICATION`

3. Run the generator with the collected inputs:

!`python -c "
import sys
from pathlib import Path
sys.path.insert(0, 'skills/create-skill/scripts')
from skill_generator import SkillGenerator, SkillConfig, SkillType

skill_name = '$1' if '$1' else 'new-skill'
trigger_phrases = []  # populated interactively by the agent
generator = SkillGenerator()
config = SkillConfig(
    name=skill_name,
    description='Created via /architect-create-skill',
    trigger_phrases=trigger_phrases,
    skill_type=SkillType.UTILITY,
)
result = generator.create_skill(config)
print(result.path)
"`

## After generation

- Read the generated `SKILL.md`, `README.md`, `scripts/*.py`, `references/*.md`, and `examples/*.md`.
- Summarize what was created.
- Prompt the user to edit the generated templates to fill in real content.
- Offer to run `/architect-validate <skill-name>` to check the new skill.

## Notes

- The generator normalizes names to kebab-case automatically.
- Generated scripts contain placeholders and TODOs that must be replaced with real logic.
