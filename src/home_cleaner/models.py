from dataclasses import dataclass
from datetime import date
from typing import Optional


@dataclass(slots=True)
class Task:
    id: int
    title: str
    room: Optional[str]
    due_date: Optional[date]
    notes: Optional[str]
    completed: bool
