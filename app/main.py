from fastapi import FastAPI
from .api import tasks
from .db.database import engine, Base
from .observability.middleware import timing_middleware

def create_app() -> FastAPI:
    app = FastAPI(title="FocusFlow API", version="0.1.0")
    Base.metadata.create_all(bind=engine)
    app.middleware('http')(timing_middleware)
    app.include_router(tasks.router)
    return app

app = create_app()
