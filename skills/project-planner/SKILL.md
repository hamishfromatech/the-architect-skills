---
name: Project Planner
description: This skill should be used when the user asks to "create a project plan", "build a project plan", "make a timeline", "create a timeline", "define milestones", "create milestones", "work breakdown structure", "WBS", "project schedule", or mentions project planning, project timeline, or task dependencies.
version: 1.0.0
---

# Project Planner Skill

Build structured project plans with timelines, milestones, work breakdowns, and dependency mapping.

## Capabilities

- Define project phases, milestones, and deliverables
- Build work breakdown structures (WBS)
- Map task dependencies and sequences
- Generate Gantt-style schedule tables
- Identify critical path and resource needs

## Process

1. **Define Scope**: Project goal, deliverables, constraints
2. **Break Down Work**: Decompose into phases, work packages, and tasks
3. **Sequence Tasks**: Identify dependencies and order
4. **Estimate Durations**: Assign effort and duration to each task
5. **Set Milestones**: Mark key checkpoints and deadlines
6. **Build Timeline**: Produce a schedule with owners and dates
7. **Review Risks**: Flag resource conflicts, dependencies, and buffer needs

## Project Plan Structure

```markdown
# Project Plan: [Project Name]

**Goal**: [Goal]
**Start Date**: [Date]
**Target End Date**: [Date]
**Owner**: [Owner]

## Phases

### Phase 1: [Name]
**Duration**: [X days]

#### Tasks
| ID | Task | Owner | Duration | Dependencies | Status |
|----|------|-------|----------|--------------|--------|
| 1.1 | [Task] | [Owner] | [Days] | None | Not Started |
| 1.2 | [Task] | [Owner] | [Days] | 1.1 | Not Started |

#### Milestones
- [Milestone] — [Target Date]

## Timeline Summary

| Phase | Start | End | Status |
|-------|-------|-----|--------|
| [Phase 1] | [Date] | [Date] | Planned |

## Key Dependencies

- [Dependency description]

## Resource Needs

- [Role / Resource]
```

## Work Breakdown Structure

Use a hierarchical numbering scheme:

```
1. Project
   1.1 Phase
       1.1.1 Work Package
           1.1.1.1 Task
           1.1.1.2 Task
       1.1.2 Work Package
   1.2 Phase
```

## Task Dependency Types

| Type | Notation | Meaning |
|------|----------|---------|
| Finish-to-Start | A → B | B starts after A finishes |
| Start-to-Start | A ↠ B | B starts after A starts |
| Finish-to-Finish | A ⇢ B | B finishes after A finishes |

Default dependency is Finish-to-Start.

## Python Scripts

The `scripts/` directory contains:
- `project_planner.py` - Build project plans, WBS, and timelines

## Usage Examples

See `examples/` directory for:
- Project plan examples
- Timeline examples
- Work breakdown examples

## References

See `references/` directory for:
- Project management best practices
- Work breakdown structure guidelines
- Timeline planning methods
