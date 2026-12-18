import uuid
from sqlalchemy.orm import Session
from sqlalchemy import select
from homelake_catalog.models.storage_location import StorageLocation

def list_storage_location(session:Session)->list[StorageLocation]:
    statement=(
         select(StorageLocation)
            .order_by(StorageLocation.name)
    )
    return list(session.scalars(statement).all())


def get_storage_location(storage_location_id:uuid.UUID,session:Session)->StorageLocation|None:
    return session.get(StorageLocation,storage_location_id)

