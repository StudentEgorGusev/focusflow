from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool
from app.main import create_app
from app.db.database import Base, get_db

def setup_test_app():
    app = create_app()
    # Один in-memory на все коннекты
    engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool
    )
    TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    Base.metadata.create_all(bind=engine)

    def override_get_db():
        db = TestingSessionLocal()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db
    return app

def test_create_and_get_task_api():
    app = setup_test_app()
    client = TestClient(app)

    resp = client.post("/tasks/", json={"title": "Learn FastAPI", "description": "Build MVP"})
    assert resp.status_code == 201, resp.text
    task = resp.json()
    assert task["title"] == "Learn FastAPI"

    get_resp = client.get(f"/tasks/{task['id']}")
    assert get_resp.status_code == 200
    assert get_resp.json()["id"] == task["id"]
