import hashlib, os
from app.db import SessionLocal, Base, engine
import app.models as models

if __name__ == "__main__":
    print("Ensuring tables...", flush=True)
    Base.metadata.create_all(bind=engine)

    plain = os.environ.get("NEW_API_KEY") or "dev-ingest-key"
    key_hash = hashlib.sha256(plain.encode()).hexdigest()

    db = SessionLocal()
    try:
        row = db.query(models.ApiKey).filter_by(key_hash=key_hash, scope="ingest").first()
        if not row:
            db.add(models.ApiKey(name="agent_ingest", key_hash=key_hash, scope="ingest"))
            db.commit()
            print("Inserted new API key hash.", flush=True)
        else:
            print("API key already exists. Reusing.", flush=True)
        print("INGEST_KEY=", plain, flush=True)
    finally:
        db.close()
