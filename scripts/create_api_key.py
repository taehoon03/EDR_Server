#!/usr/bin/env python
import os
import sys
import secrets
import hashlib
from sqlalchemy import inspect

# ✅ app 경로 인식 보정
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.db import SessionLocal, Base, engine
from app import models


def ensure_tables():
    print("Ensuring tables...")
    Base.metadata.create_all(bind=engine)
    print("Tables:", inspect(engine).get_table_names())


def main():
    ensure_tables()
    db = SessionLocal()
    try:
        name = "dev-ingest-key"
        raw_key = secrets.token_hex(16)
        key_hash = hashlib.sha256(raw_key.encode()).hexdigest()

        obj = models.ApiKey(name=name, key_hash=key_hash, scope="ingest")
        db.add(obj)
        db.commit()
        db.refresh(obj)

        print(f"API key created (id={obj.id}, name={obj.name}, scope={obj.scope})")
        print(f"Use this key (keep secret): {raw_key}")
    finally:
        db.close()


if __name__ == "__main__":
    main()
