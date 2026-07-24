# Project Planning Reference Guide

## Overview

This guide covers best practices for building project plans, work breakdown structures, and timelines.

## Project Plan Components

### Scope
Define the project goal, deliverables, constraints, and success criteria before adding tasks.

### Phases
Group related work into phases. Each phase should have a clear outcome or milestone.

### Work Breakdown Structure (WBS)
Decompose work hierarchically:

```
1. Project
   1.1 Phase
       1.1.1 Work Package
           1.1.1.1 Task
```

### Tasks
Each task should have:
- A clear name
- An owner
- A duration estimate
- Any dependencies
- A status

### Milestones
Milestones are zero-duration checkpoints that mark progress. Place them at phase boundaries or before critical handoffs.

## Dependency Types

- **Finish-to-Start (default)**: Task B cannot start until Task A finishes
- **Start-to-Start**: Task B starts when Task A starts
- **Finish-to-Finish**: Task B finishes when Task A finishes

The planner currently uses sequential finish-to-start scheduling within each phase.

## Best Practices

1. **Estimate with buffers**: Add 10-20% buffer for uncertainty
2. **Limit dependencies**: Too many dependencies make schedules fragile
3. **Name owners explicitly**: Avoid "TBD" owners
4. **Use milestones sparingly**: One or two per phase is usually enough
5. **Review durations**: Check that the total duration matches the target end date
6. **Flag risks**: Note resource conflicts, external approvals, and long lead times

## Common Patterns

### Simple project plan
```python
from scripts.project_planner import ProjectPlanner, ProjectConfig, Phase, Task

config = ProjectConfig(name="Audit", start_date="2026-08-01")
phase = Phase(name="Fieldwork")
phase.add_task(Task(name="Data collection", duration_days=5, owner="Analyst"))
ProjectPlanner(config).add_phase(phase).build().to_markdown()
```

### Multi-phase plan
Add multiple Phase objects and call `add_phase()` for each.

## Troubleshooting

### Negative dates
Ensure start_date is before end_date and task durations are positive.

### Overlapping phases
The planner schedules phases sequentially. If tasks need to overlap, split them into separate phases or add them to the same phase.

## Related Resources

- PMBOK / project management standards
- Critical path method references
- Agile planning guides
