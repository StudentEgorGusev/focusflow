from datetime import datetime
from typing import Optional, Iterable
from ..domain.models import Task
from ..db.repositories import TaskRepository
from ..db.models import TaskORM

def orm_to_domain(o: TaskORM) -> Task:
    return Task(
        id=o.id,
        title=o.title,
        description=o.description,
        status=o.status,
        due_date=o.due_date,
        created_at=o.created_at,
    )

class TaskService:
    def __init__(self, repo: TaskRepository):
        self.repo = repo

    def create_task(self, title: str, description: Optional[str], due_date: Optional[datetime]) -> Task:
        task_orm = self.repo.create(title=title, description=description, due_date=due_date)
        return orm_to_domain(task_orm)

    def get_task(self, task_id: int) -> Optional[Task]:
        t = self.repo.get(task_id)
        return orm_to_domain(t) if t else None

    def list_tasks(self, limit: int = 50, offset: int = 0) -> Iterable[Task]:
        return [orm_to_domain(x) for x in self.repo.list(limit=limit, offset=offset)]
