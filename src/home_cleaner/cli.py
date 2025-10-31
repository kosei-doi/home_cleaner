from datetime import date
from typing import Optional

import typer
from rich.console import Console
from rich.table import Table

from . import __version__
from .storage import add_task, complete_task, delete_task, list_tasks

app = typer.Typer(help="Manage and organize your home cleaning tasks.")
console = Console()


def parse_date(due: Optional[str]) -> Optional[date]:
    if not due:
        return None
    try:
        return date.fromisoformat(due)
    except ValueError as exc:
        raise typer.BadParameter("Use ISO format YYYY-MM-DD") from exc


@app.callback()
def version_callback(
    version: Optional[bool] = typer.Option(
        None, "--version", callback=None, is_eager=True, help="Show version and exit"
    )
):
    if version:
        console.print(f"home-cleaner v{__version__}")
        raise typer.Exit()


@app.command()
def add(
    title: str = typer.Argument(..., help="Short description of the task"),
    room: Optional[str] = typer.Option(None, help="Room name, e.g., kitchen, bathroom"),
    due: Optional[str] = typer.Option(None, help="Due date YYYY-MM-DD"),
    notes: Optional[str] = typer.Option(None, help="Additional notes"),
):
    """Add a new cleaning task."""
    task = add_task(title=title, room=room, due_date=parse_date(due), notes=notes)
    console.print(f"Added task [bold]{task.id}[/bold]: {task.title}")


@app.command("list")
def list_cmd(
    all: bool = typer.Option(True, "--all/--pending", help="Show all or only pending tasks")
):
    """List tasks."""
    tasks = list_tasks(include_completed=all)
    table = Table(title="Home Cleaner Tasks")
    table.add_column("ID", justify="right")
    table.add_column("Title")
    table.add_column("Room")
    table.add_column("Due")
    table.add_column("Completed")

    for t in tasks:
        table.add_row(str(t.id), t.title, t.room or "-", t.due_date.isoformat() if t.due_date else "-", "?" if t.completed else " ")

    console.print(table)


@app.command()
def complete(task_id: int = typer.Argument(..., help="ID of the task to complete")):
    """Mark a task as completed."""
    task = complete_task(task_id)
    console.print(f"Completed task [bold]{task.id}[/bold]: {task.title}")


@app.command()
def remove(task_id: int = typer.Argument(..., help="ID of the task to remove")):
    """Delete a task."""
    delete_task(task_id)
    console.print(f"Removed task [bold]{task_id}[/bold]")


if __name__ == "__main__":
    app()
