from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..security import get_db
from .. import models

router = APIRouter(prefix="/api/v1/alerts", tags=["alerts"])

@router.get("")
def list_alerts(db: Session = Depends(get_db)):
    alerts = db.query(models.Alert).order_by(models.Alert.id.desc()).limit(50).all()
    return [
        {
            "id": a.id,
            "rule": a.rule.name if a.rule else None,
            "severity": a.severity,
            "message": a.message,
            "detected_at": a.detected_at
        }
        for a in alerts
    ]
