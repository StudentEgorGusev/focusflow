from dataclasses import dataclass
from datetime import datetime

@dataclass
class Task:
    id: int | None
    title: str
    description: str | None
    status: str
    due_date: datetime | None
    created_at: datetime | None
