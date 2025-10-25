from fastapi import FastAPI
import time
from sqlalchemy.exc import OperationalError
from .db import engine
from .routers import health, ingest, events, rules  # ✅ rules 반드시 포함

app = FastAPI(title="EDR Server", version="0.1")

@app.on_event("startup")
def init_db_with_retry():
    from .db import Base
    from . import models
    for _ in range(30):
        try:
            Base.metadata.create_all(bind=engine)
            print("✅ Database tables created successfully!")
            break
        except OperationalError:
            print("⏳ Waiting for DB to be ready...")
            time.sleep(2)

app.include_router(health.router)
app.include_router(ingest.router)
app.include_router(events.router)
app.include_router(rules.router)
