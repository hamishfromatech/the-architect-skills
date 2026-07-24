---
description: Validate all skills or a specific skill in The Architect
argument-hint: [skill-name]
allowed-tools: Read, Bash(python:*)
---

# /architect-validate

Validate the structure and required files of The Architect skills using the existing `SkillValidator`.

## Steps

1. Run the validator from `skills/create-skill/scripts/validator.py`.
2. If `$1` is provided, validate only `skills/$1/`.
3. If `$1` is not provided, validate every skill directory under `skills/`.

Use this command:

!`python -c "
import sys
from pathlib import Path
sys.path.insert(0, 'skills/create-skill/scripts')
from validator import SkillValidator

target = '$1' if '$1' else None
skill_dirs = [Path('skills', target)] if target else sorted(Path('skills').iterdir())

results = []
for skill_dir in skill_dirs:
    if not skill_dir.is_dir() or not (skill_dir / 'SKILL.md').exists():
        continue
    validator = SkillValidator(skill_dir)
    result = validator.validate_all()
    status = '✓ valid' if result.valid else '✗ invalid'
    results.append(f'{skill_dir.name}: {status}')
    for error in result.errors:
        results.append(f'  - {error}')
    for warning in result.warnings:
        results.append(f'  - warning: {warning}')

print('\n'.join(results))
"`

## Output format

Report a summary line first, e.g.:

```
Validated N skills: X passed, Y failed
```

Then list each skill with its status and any errors or warnings.

If `$1` points to a non-existent skill, report that and list available skills.
