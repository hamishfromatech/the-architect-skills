# Project Planner

Build project plans, timelines, milestones, and work breakdown structures.

## Overview

The Project Planner skill turns project requirements into structured plans with phases, tasks, dependencies, milestones, and Gantt-style schedule tables.

## Files

- `SKILL.md` - Skill definition and usage guidance
- `scripts/project_planner.py` - Core project planning module
- `references/project_planning_guide.md` - Planning best practices
- `examples/project_planning_examples.md` - Usage examples

## Quick Start

```python
from scripts.project_planner import ProjectPlanner, ProjectConfig, Phase, Task

config = ProjectConfig(
    name="Website Redesign",
    start_date="2026-08-01",
    owner="Jane Doe",
)

phase = Phase(name="Discovery", duration_days=10)
phase.add_task(Task(name="Requirements gathering", duration_days=5, owner="Analyst"))
phase.add_task(Task(name="Stakeholder interviews", duration_days=5, owner="PM", dependencies=["Requirements gathering"]))

planner = ProjectPlanner(config)
planner.add_phase(phase)
plan = planner.build()
print(plan.to_markdown())
```

## Trigger Phrases

- "create a project plan"
- "build a timeline"
- "define milestones"
- "work breakdown structure"
