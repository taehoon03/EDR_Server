from sqlalchemy import Column, Integer, String, DateTime, Boolean, Text, ForeignKey, JSON
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from .db import Base

class ApiKey(Base):
    __tablename__ = "api_keys"
    id = Column(Integer, primary_key=True)
    name = Column(String(120))
    key_hash = Column(String(128), unique=True, index=True)
    scope = Column(String(32))
    created_at = Column(DateTime, server_default=func.now())
    last_used_at = Column(DateTime)

class Event(Base):
    __tablename__ = "events"
    id = Column(Integer, primary_key=True, index=True)
    agent_hostname = Column(String)
    event_type = Column(String)
    created_at = Column(DateTime, server_default=func.now())

class Rule(Base):
    __tablename__ = "rules"
    id = Column(Integer, primary_key=True)
    name = Column(String(128), unique=True)
    severity = Column(String(16))
    condition_expr = Column(Text)  # e.g. "'mimikatz' in process.lower()"
    created_at = Column(DateTime, server_default=func.now())

class Alert(Base):
    __tablename__ = "alerts"
    id = Column(Integer, primary_key=True)
    event_id = Column(Integer, ForeignKey("events.id"))
    rule_id = Column(Integer, ForeignKey("rules.id"))
    severity = Column(String(16))
    detected_at = Column(DateTime, server_default=func.now())
    message = Column(Text)

    event = relationship("Event", backref="alerts")
    rule = relationship("Rule", backref="alerts")
