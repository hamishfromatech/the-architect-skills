# Project Planner Examples

## Example 1: Simple Two-Phase Plan

```python
from scripts.project_planner import ProjectPlanner, ProjectConfig, Phase, Task

config = ProjectConfig(
    name="Quarterly Financial Review",
    start_date="2026-08-01",
    owner="Finance Team",
)

phase1 = Phase(name="Data Collection")
phase1.add_task(Task(name="Gather reports", duration_days=3, owner="Analyst"))
phase1.add_task(Task(name="Validate data", duration_days=2, owner="Analyst", dependencies=["Gather reports"]))

phase2 = Phase(name="Reporting")
phase2.add_task(Task(name="Draft findings", duration_days=3, owner="Manager"))
phase2.add_task(Task(name="Review with leadership", duration_days=1, owner="CFO", dependencies=["Draft findings"]))

plan = ProjectPlanner(config).add_phase(phase1).add_phase(phase2).build()
print(plan.to_markdown())
```

**Output** (excerpt):

```markdown
# Project Plan: Quarterly Financial Review

**Start Date**: 2026-08-01
**Owner**: Finance Team

## Phases

### Phase 1: Data Collection
**Duration**: 5 days
**Dates**: 2026-08-01 to 2026-08-05

#### Tasks

| ID | Task | Owner | Duration | Dependencies | Status |
|----|------|-------|----------|--------------|--------|
| 1.1 | Gather reports | Analyst | 3 days | None | Not Started |
| 1.2 | Validate data | Analyst | 2 days | Gather reports | Not Started |
```

## Example 2: Plan with Milestones

```python
from scripts.project_planner import ProjectPlanner, ProjectConfig, Phase, Task, Milestone

config = ProjectConfig(
    name="Website Redesign",
    start_date="2026-09-01",
    goal="Launch redesigned public website.",
)

design = Phase(name="Design")
design.add_task(Task(name="Wireframes", duration_days=5, owner="Designer"))
design.add_task(Task(name="Visual design", duration_days=7, owner="Designer", dependencies=["Wireframes"]))
design.add_milestone(Milestone(name="Design approved", offset_days=11, description="Sign-off from marketing"))

dev = Phase(name="Development")
dev.add_task(Task(name="Frontend build", duration_days=10, owner="Developer"))
dev.add_task(Task(name="CMS integration", duration_days=5, owner="Developer", dependencies=["Frontend build"]))

plan = ProjectPlanner(config).add_phase(design).add_phase(dev).build()
print(plan.to_markdown())
```

## Example 3: Work Breakdown Style

```python
from scripts.project_planner import ProjectPlanner, ProjectConfig, Phase, Task

config = ProjectConfig(name="Market Research", start_date="2026-10-01")

planning = Phase(name="Planning")
planning.add_task(Task(name="Define research questions", duration_days=2, owner="PM"))
planning.add_task(Task(name="Select methodology", duration_days=2, owner="Researcher"))

fieldwork = Phase(name="Fieldwork")
fieldwork.add_task(Task(name="Run surveys", duration_days=7, owner="Researcher"))
fieldwork.add_task(Task(name="Conduct interviews", duration_days=5, owner="Researcher"))

analysis = Phase(name="Analysis")
analysis.add_task(Task(name="Analyze results", duration_days=5, owner="Analyst"))
analysis.add_task(Task(name="Write report", duration_days=3, owner="Analyst", dependencies=["Analyze results"]))

plan = ProjectPlanner(config).add_phase(planning).add_phase(fieldwork).add_phase(analysis).build()
print(plan.to_markdown())
```

## Common Use Cases

### Launch plan
Use a milestone for the launch date and phases for pre-launch, launch, and post-launch activities.

### Event plan
Break into logistics, marketing, content, and follow-up phases.

### Consulting engagement
Map discovery, design, implementation, and handoff phases with clear deliverables.

## Tips

- Keep task durations in whole days for simplicity
- Use dependencies only when sequence actually matters
- Validate the total duration against your deadline
