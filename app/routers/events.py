# app/routers/events.py
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..db import SessionLocal
from .. import models

router = APIRouter(prefix="/api/v1/events", tags=["events"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("")
def list_events(db: Session = Depends(get_db)):
    return db.query(models.Event).all()
