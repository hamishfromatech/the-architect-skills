"""
Project Planner - Build project plans, timelines, and work breakdowns.

This module provides utilities for defining project phases, tasks,
milestones, dependencies, and schedule tables.
"""

from dataclasses import dataclass, field
from datetime import datetime, timedelta
from typing import List, Optional


@dataclass
class Task:
    """A single project task."""
    name: str
    duration_days: int
    owner: str = ""
    dependencies: List[str] = field(default_factory=list)
    status: str = "Not Started"


@dataclass
class Milestone:
    """A project milestone."""
    name: str
    offset_days: int
    description: str = ""


@dataclass
class Phase:
    """A project phase containing tasks and milestones."""
    name: str
    duration_days: int = 0
    tasks: List[Task] = field(default_factory=list)
    milestones: List[Milestone] = field(default_factory=list)

    def add_task(self, task: Task) -> "Phase":
        """
        Add a task to the phase.

        Args:
            task: Task to add

        Returns:
            Self for chaining
        """
        self.tasks.append(task)
        return self

    def add_milestone(self, milestone: Milestone) -> "Phase":
        """
        Add a milestone to the phase.

        Args:
            milestone: Milestone to add

        Returns:
            Self for chaining
        """
        self.milestones.append(milestone)
        return self

    def calculate_duration(self) -> int:
        """
        Calculate phase duration from tasks if not explicitly set.

        Returns:
            Duration in days
        """
        if self.duration_days:
            return self.duration_days
        return sum(task.duration_days for task in self.tasks)


@dataclass
class ProjectConfig:
    """Configuration for a project plan."""
    name: str
    start_date: str
    owner: str = ""
    goal: str = ""
    end_date: str = ""


@dataclass
class ProjectPlan:
    """Final project plan output."""
    config: ProjectConfig
    phases: List[Phase]

    def _parse_date(self, date_str: str) -> datetime:
        """Parse a YYYY-MM-DD date string."""
        return datetime.strptime(date_str, "%Y-%m-%d")

    def _format_date(self, date: datetime) -> str:
        """Format a datetime as YYYY-MM-DD."""
        return date.strftime("%Y-%m-%d")

    def _calculate_phase_dates(self) -> List[tuple[str, str]]:
        """Calculate start and end dates for each phase."""
        start = self._parse_date(self.config.start_date)
        dates = []
        cursor = start
        for phase in self.phases:
            duration = phase.calculate_duration()
            end = cursor + timedelta(days=duration - 1)
            dates.append((self._format_date(cursor), self._format_date(end)))
            cursor = end + timedelta(days=1)
        return dates

    def _calculate_task_dates(self, phase_start: datetime, tasks: List[Task]) -> List[tuple[str, str]]:
        """Calculate start and end dates for tasks in a phase."""
        cursor = phase_start
        dates = []
        for task in tasks:
            end = cursor + timedelta(days=task.duration_days - 1)
            dates.append((self._format_date(cursor), self._format_date(end)))
            cursor = end + timedelta(days=1)
        return dates

    def to_markdown(self) -> str:
        """
        Convert the project plan to Markdown.

        Returns:
            Markdown-formatted project plan
        """
        lines = [
            f"# Project Plan: {self.config.name}",
            "",
        ]

        if self.config.goal:
            lines.append(f"**Goal**: {self.config.goal}")

        lines.extend([
            f"**Start Date**: {self.config.start_date}",
        ])

        if self.config.end_date:
            lines.append(f"**Target End Date**: {self.config.end_date}")

        if self.config.owner:
            lines.append(f"**Owner**: {self.config.owner}")

        lines.append("")
        lines.append("## Phases")
        lines.append("")

        phase_dates = self._calculate_phase_dates()
        phase_start = self._parse_date(self.config.start_date)

        for idx, (phase, (phase_start_str, phase_end_str)) in enumerate(zip(self.phases, phase_dates), 1):
            lines.append(f"### Phase {idx}: {phase.name}")
            lines.append(f"**Duration**: {phase.calculate_duration()} days")
            lines.append(f"**Dates**: {phase_start_str} to {phase_end_str}")
            lines.append("")

            if phase.tasks:
                lines.append("#### Tasks")
                lines.append("")
                lines.append("| ID | Task | Owner | Duration | Dependencies | Status |")
                lines.append("|----|------|-------|----------|--------------|--------|")

                task_dates = self._calculate_task_dates(phase_start, phase.tasks)
                for t_idx, (task, (task_start, task_end)) in enumerate(zip(phase.tasks, task_dates), 1):
                    deps = ", ".join(task.dependencies) if task.dependencies else "None"
                    lines.append(
                        f"| {idx}.{t_idx} | {task.name} | {task.owner} | {task.duration_days} days | {deps} | {task.status} |"
                    )
                lines.append("")
                phase_start = self._parse_date(phase_end_str) + timedelta(days=1)

            if phase.milestones:
                lines.append("#### Milestones")
                lines.append("")
                for milestone in phase.milestones:
                    milestone_date = self._parse_date(phase_start_str) + timedelta(days=milestone.offset_days)
                    lines.append(f"- **{milestone.name}** - {self._format_date(milestone_date)}")
                    if milestone.description:
                        lines.append(f"  - {milestone.description}")
                lines.append("")

        lines.append("## Timeline Summary")
        lines.append("")
        lines.append("| Phase | Start | End | Duration |")
        lines.append("|-------|-------|-----|----------|")
        for phase, (start, end) in zip(self.phases, phase_dates):
            lines.append(f"| {phase.name} | {start} | {end} | {phase.calculate_duration()} days |")

        return "\n".join(lines)


class ProjectPlanner:
    """Build project plans from configuration and phases."""

    def __init__(self, config: ProjectConfig):
        """
        Initialize the planner.

        Args:
            config: Project configuration
        """
        self.config = config
        self.phases: List[Phase] = []

    def add_phase(self, phase: Phase) -> "ProjectPlanner":
        """
        Add a phase to the plan.

        Args:
            phase: Phase to add

        Returns:
            Self for chaining
        """
        self.phases.append(phase)
        return self

    def build(self) -> ProjectPlan:
        """
        Build the final project plan.

        Returns:
            ProjectPlan with calculated dates
        """
        return ProjectPlan(config=self.config, phases=self.phases)


if __name__ == "__main__":
    # Example usage
    config = ProjectConfig(
        name="Q3 Product Launch",
        start_date="2026-08-01",
        owner="Alex Morgan",
        goal="Launch the updated product line by end of Q3.",
        end_date="2026-09-30",
    )

    planning = Phase(name="Planning", duration_days=10)
    planning.add_task(Task(name="Define launch goals", duration_days=3, owner="PM"))
    planning.add_task(Task(name="Confirm budget", duration_days=5, owner="Finance"))
    planning.add_milestone(Milestone(name="Launch plan approved", offset_days=9))

    execution = Phase(name="Execution", duration_days=30)
    execution.add_task(Task(name="Finalize marketing assets", duration_days=10, owner="Marketing"))
    execution.add_task(Task(name="Prepare sales training", duration_days=7, owner="Sales"))
    execution.add_task(Task(name="Launch event", duration_days=1, owner="Events", dependencies=["Finalize marketing assets"]))

    planner = ProjectPlanner(config)
    planner.add_phase(planning)
    planner.add_phase(execution)
    plan = planner.build()

    print(plan.to_markdown())
