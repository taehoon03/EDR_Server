from sqlalchemy.orm import Session
from app import models
import datetime

def evaluate_event_against_rules(db: Session, event: models.Event):
    """저장된 모든 룰을 불러와서, event가 탐지조건을 만족하면 Alert 생성"""
    rules = db.query(models.Rule).filter(models.Rule.enabled == True).all()
    alerts_created = 0

    for rule in rules:
        try:
            # condition_expr를 안전하게 평가하기 위한 제한된 context
            ctx = {
                "event_type": event.event_type,
                "severity": event.severity,
                "user": event.user or "",
                "process": event.process or "",
                "file_path": event.file_path or "",
            }

            # eval() 은 위험하므로, 제한된 locals만 전달
            if eval(rule.condition_expr, {"__builtins__": {}}, ctx):
                alert = models.Alert(
                    event_id=event.id,
                    rule_id=rule.id,
                    severity=rule.severity,
                    detected_at=datetime.datetime.utcnow(),
                    message=f"[{rule.name}] rule triggered for event {event.id}"
                )
                db.add(alert)
                alerts_created += 1
        except Exception as e:
            print(f"Rule '{rule.name}' evaluation error:", e)

    if alerts_created > 0:
        db.commit()
    return alerts_created
