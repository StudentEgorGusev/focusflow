from sqlalchemy.orm import Session
from .models import TaskORM
from datetime import datetime
from typing import Optional, Iterable

class TaskRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, title: str, description: Optional[str], due_date: Optional[datetime]) -> TaskORM:
        task = TaskORM(title=title, description=description, due_date=due_date, status="todo")
        self.db.add(task)
        self.db.commit()
        self.db.refresh(task)
        return task

    def get(self, task_id: int) -> Optional[TaskORM]:
        return self.db.get(TaskORM, task_id)

    def list(self, limit: int = 50, offset: int = 0) -> Iterable[TaskORM]:
        return (
            self.db.query(TaskORM)
            .order_by(TaskORM.created_at.desc())
            .offset(offset)
            .limit(limit)
            .all()
        )
