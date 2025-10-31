import os
import sqlite3
from contextlib import contextmanager
from datetime import date
from pathlib import Path
from typing import Generator, Iterable, Optional

from .models import Task


def _get_db_path() -> Path:
    home = os.environ.get("HOME", ".")
    app_dir = Path(home) / ".local" / "share" / "home_cleaner"
    return app_dir / "home_cleaner.db"


def _ensure_db() -> None:
    db_path = _get_db_path()
    db_path.parent.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(db_path) as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                room TEXT,
                due_date TEXT,
                notes TEXT,
                completed INTEGER NOT NULL DEFAULT 0
            );
            """
        )


@contextmanager
def _connect() -> Generator[sqlite3.Connection, None, None]:
    _ensure_db()
    db_path = _get_db_path()
    conn = sqlite3.connect(db_path)
    try:
        yield conn
    finally:
        conn.close()


def _row_to_task(row: tuple) -> Task:
    task_id, title, room, due_str, notes, completed = row
    due = date.fromisoformat(due_str) if due_str else None
    return Task(
        id=int(task_id),
        title=title,
        room=room,
        due_date=due,
        notes=notes,
        completed=bool(completed),
    )


def add_task(title: str, room: Optional[str], due_date: Optional[date], notes: Optional[str]) -> Task:
    with _connect() as conn:
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO tasks (title, room, due_date, notes, completed) VALUES (?, ?, ?, ?, 0)",
            (title, room, due_date.isoformat() if due_date else None, notes),
        )
        conn.commit()
        task_id = cur.lastrowid
        return get_task(task_id)


def list_tasks(include_completed: bool = True) -> Iterable[Task]:
    with _connect() as conn:
        cur = conn.cursor()
        if include_completed:
            cur.execute("SELECT id, title, room, due_date, notes, completed FROM tasks ORDER BY completed, due_date IS NULL, due_date")
        else:
            cur.execute(
                "SELECT id, title, room, due_date, notes, completed FROM tasks WHERE completed = 0 ORDER BY due_date IS NULL, due_date"
            )
        rows = cur.fetchall()
        return [_row_to_task(r) for r in rows]


def get_task(task_id: int) -> Task:
    with _connect() as conn:
        cur = conn.cursor()
        cur.execute(
            "SELECT id, title, room, due_date, notes, completed FROM tasks WHERE id = ?",
            (task_id,),
        )
        row = cur.fetchone()
        if not row:
            raise ValueError(f"Task {task_id} not found")
        return _row_to_task(row)


def complete_task(task_id: int) -> Task:
    with _connect() as conn:
        conn.execute("UPDATE tasks SET completed = 1 WHERE id = ?", (task_id,))
        conn.commit()
        return get_task(task_id)


def delete_task(task_id: int) -> None:
    with _connect() as conn:
        conn.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
        conn.commit()

