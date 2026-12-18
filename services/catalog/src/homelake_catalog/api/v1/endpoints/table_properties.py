from fastapi import APIRouter,status,Depends, HTTPException
from sqlalchemy.orm import Session
import uuid
from homelake_catalog.models.table_property import TableProperty
from homelake_catalog.schemas.table_property import TablePropertyResponse
from homelake_catalog.db.dependencies import get_db
from homelake_catalog.services import table_property as property_service
from homelake_catalog.core.exceptions import  TableNotFoundError

router= APIRouter(tags=["Tables Properties"])

@router.get(
    "/tables/{table_id}/properties",
    response_model=list[TablePropertyResponse],
)
def list_properties(
        table_id:uuid.UUID,
        session:Session=Depends(get_db)
    )->list[TableProperty]:
    try:
        return property_service.list_table_properties(session,table_id)
    except TableNotFoundError as e :
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e)
        ) from e


@router.get(
    '/properties/{table_property_id}',
    response_model=TablePropertyResponse
)
def get_table_property(
    table_property_id:uuid.UUID,
    session:Session=Depends(get_db)
    )->TableProperty:
    property=property_service.get_table_property(
        session=session,
        table_property_id=table_property_id
    )
    if property is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f'Table Property {table_property_id} not found'
        )
    return property

    


