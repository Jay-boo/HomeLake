from fastapi import APIRouter,status,Depends, HTTPException, Response
from sqlalchemy.orm import Session
import uuid
from homelake_catalog.models.table import Table
from homelake_catalog.models.schema import Schema
from homelake_catalog.schemas.table import  TableResponse,TableCreate,TableUpdate
from homelake_catalog.db.dependencies import get_db
from homelake_catalog.services import table as table_service
from homelake_catalog.core.exceptions import  SchemaNotFoundError, StorageLocationNotFoundError, TableAlreadyExistsError

router= APIRouter(tags=["Tables"])




@router.post(
    "/schemas/{schema_id}/tables",
    response_model=TableResponse,
    status_code=status.HTTP_201_CREATED
)
def create_table(
    schema_id:uuid.UUID,
    payload:TableCreate,
    session:Session=Depends(get_db)
)->Table:
    try:
        return table_service.create_table(
            session,
            schema_id=schema_id,
            payload=payload
            )

    except  StorageLocationNotFoundError as e:
        raise  HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e)
        ) from e
    except SchemaNotFoundError as e:
        raise  HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e)
        ) from e
    except TableAlreadyExistsError as e:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(e)
        ) from e




@router.get("/schemas/{schema_id}/tables",
            response_model=list[TableResponse],
            )
def list_tables(schema_id:uuid.UUID,session:Session=Depends(get_db)):
    if session.get(Schema,schema_id) is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Schema '{schema_id}' not found."
        )
    return table_service.list_tables(session=session,schema_id=schema_id)




@router.get("/tables/{table_id}",response_model=TableResponse)
def get_table(table_id:uuid.UUID,session:Session=Depends(get_db)):
    table=table_service.get_table(session,table_id=table_id)
    if table is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Table '{table_id}' not found"
        )
    return table


@router.patch("/tables/{table_id}",response_model=TableResponse)
def udpate_table(table_id:uuid.UUID,payload:TableUpdate,session:Session=Depends(get_db)):
    table=table_service.get_table(session,table_id=table_id)
    if table is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Table '{table_id}' not found"
        )
    try:
        return table_service.update_table(session,table=table,payload=payload)
    except TableAlreadyExistsError as e:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(e)
        ) from e



@router.delete(
    "/tables/{table_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def delete_table(
    table_id:uuid.UUID,
    session:Session= Depends(get_db)
):
    table=get_table(table_id,session)
    if table is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Schema '{table_id}' not found"
        )
    table_service.delete_table(session,table=table)
    return Response(status_code=status.HTTP_204_NO_CONTENT)