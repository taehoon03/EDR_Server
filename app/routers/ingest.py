from fastapi import APIRouter, Request
from fastapi.responses import JSONResponse
from ..db import SessionLocal
from .. import models

router = APIRouter(prefix="/api/v1", tags=["ingest"])

@router.post("/ingest")
async def ingest_event(request: Request):
    data = await request.json()
    db = SessionLocal()
    created = 0
    try:
        for e in data.get("events", []):
            ev = models.Event(
                agent_hostname=e.get("agent_hostname"),
                event_type=e.get("event_type"),
            )
            db.add(ev)
            created += 1
        db.commit()
    except Exception as ex:
        db.rollback()
        return JSONResponse(status_code=500, content={"error": str(ex)})
    finally:
        db.close()
    return {"inserted": created}

