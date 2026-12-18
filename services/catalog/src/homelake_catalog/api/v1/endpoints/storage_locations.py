from fastapi import APIRouter,status,Depends, HTTPException, Response
from sqlalchemy.orm import Session
import uuid
from homelake_catalog.schemas.storage_location import StorageLocationResponse
from homelake_catalog.db.dependencies import get_db
from homelake_catalog.services import storage_location as storage_location_service
from homelake_catalog.core.exceptions import SchemaAlreadyExistsError

router= APIRouter(
    prefix="/storage-locations",
    tags=["Storage Location"]
)






@router.get("",
            response_model=list[StorageLocationResponse],
            )
def list_storage_location(session:Session=Depends(get_db)):
    return storage_location_service.list_storage_location(session=session)


@router.get("/{storage_location_id}",
            response_model=StorageLocationResponse)
def get_storage_location(storage_location_id:uuid.UUID,session:Session=Depends(get_db)):
    location=storage_location_service.get_storage_location(
        storage_location_id=storage_location_id,
        session=session
    )
    if location is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Storage location '{storage_location_id}' not found"
        )
