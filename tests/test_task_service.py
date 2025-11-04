from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.db.database import Base
from app.db.repositories import TaskRepository
from app.services.task_service import TaskService

def make_test_session():
    engine = create_engine("sqlite:///:memory:", connect_args={"check_same_thread": False})
    TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    Base.metadata.create_all(bind=engine)
    return TestingSessionLocal()

def test_create_and_get_task_service():
    session = make_test_session()
    repo = TaskRepository(session)
    service = TaskService(repo)
    created = service.create_task("Write tests", "Cover service layer", None)
    assert created.id is not None
    fetched = service.get_task(created.id)
    assert fetched is not None
    assert fetched.title == "Write tests"
