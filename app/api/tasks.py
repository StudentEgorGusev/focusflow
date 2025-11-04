from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..schemas.task import TaskCreate, TaskRead
from ..db.database import get_db
from ..db.repositories import TaskRepository
from ..services.task_service import TaskService

router = APIRouter(prefix="/tasks", tags=["tasks"])

@router.post("/", response_model=TaskRead, status_code=201)
def create_task(payload: TaskCreate, db: Session = Depends(get_db)):
    service = TaskService(TaskRepository(db))
    created = service.create_task(title=payload.title, description=payload.description, due_date=payload.due_date)
    return TaskRead(**created.__dict__)

@router.get("/{task_id}", response_model=TaskRead)
def get_task(task_id: int, db: Session = Depends(get_db)):
    service = TaskService(TaskRepository(db))
    t = service.get_task(task_id)
    if not t:
        raise HTTPException(status_code=404, detail="Task not found")
    return TaskRead(**t.__dict__)

@router.get("/", response_model=list[TaskRead])
def list_tasks(limit: int = 50, offset: int = 0, db: Session = Depends(get_db)):
    service = TaskService(TaskRepository(db))
    tasks = service.list_tasks(limit=limit, offset=offset)
    return [TaskRead(**t.__dict__) for t in tasks]
