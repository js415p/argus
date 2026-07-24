"""CLI interface for Argus."""

import json

import click

from argus.core.engine import ArgusEngine
from argus.logger import get_logger
from argus.models.goal import GoalInput, Preferences

logger = get_logger(__name__)


@click.group()
def main():
    """Argus - Autonomous Research Intelligence System"""
    pass


@main.command()
@click.option("--title", "-t", required=True, help="Research goal title")
@click.option("--description", "-d", required=True, help="Research goal description")
@click.option("--constraints", "-c", multiple=True, help="Research constraints")
@click.option("--prefer-sources", multiple=True, help="Preferred sources")
@click.option("--exclude-sources", multiple=True, help="Excluded sources")
def goal(title, description, constraints, prefer_sources, exclude_sources):
    """Process a research goal."""
    preferences = Preferences(
        prefer_sources=list(prefer_sources),
        exclude_sources=list(exclude_sources),
    )

    goal_input = GoalInput(
        title=title,
        description=description,
        constraints=list(constraints),
        preferences=preferences,
    )

    engine = ArgusEngine()
    result = engine.run(goal_input)

    click.echo(json.dumps(result, indent=2, default=str))


@main.command()
@click.option("--title", "-t", required=True, help="Research goal title")
@click.option("--description", "-d", required=True, help="Research goal description")
@click.option("--prefer-sources", multiple=True, help="Preferred sources")
@click.option("--exclude-sources", multiple=True, help="Excluded sources")
def full(title, description, prefer_sources, exclude_sources):
    """Run full research pipeline."""
    preferences = Preferences(
        prefer_sources=list(prefer_sources),
        exclude_sources=list(exclude_sources),
    )

    goal_input = GoalInput(
        title=title,
        description=description,
        preferences=preferences,
    )

    engine = ArgusEngine()
    result = engine.run(goal_input)

    if result.get("status") == "clarifying":
        click.echo("Goal is ambiguous. Please clarify:")
        for q in result.get("questions", []):
            click.echo(f"  - {q}")
    else:
        click.echo("Research completed!")
        click.echo(f"Goal ID: {result.get('goal_id')}")
        report = result.get("report", {})
        click.echo(f"Title: {report.get('title')}")
        click.echo(f"Summary: {report.get('summary')}")
        click.echo(f"Conclusion: {report.get('conclusion')}")
        click.echo(f"Confidence: {report.get('confidence_score')}")


if __name__ == "__main__":
    main()
