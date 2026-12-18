from homelake_catalog.db.session import SessionLocal
from collections.abc import Generator
from sqlalchemy.orm import Session

def get_db()->Generator[Session,None,None]:
    with SessionLocal() as session:
        yield session
