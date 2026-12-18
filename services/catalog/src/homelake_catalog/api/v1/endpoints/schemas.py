from fastapi import APIRouter,status,Depends, HTTPException, Response
from sqlalchemy.orm import Session
import uuid
from homelake_catalog.models.schema import Schema
from homelake_catalog.models.catalog import Catalog
from homelake_catalog.schemas.schema import SchemaResponse,SchemaCreate,SchemaUpdate
from homelake_catalog.db.dependencies import get_db
from homelake_catalog.services import schema as schema_service
from homelake_catalog.core.exceptions import SchemaAlreadyExistsError,CatalogNotFoundError

router= APIRouter(tags=["Schemas"])




@router.post(
    "/catalogs/{catalog_id}/schemas",
    response_model=SchemaResponse,
    status_code=status.HTTP_201_CREATED
)
def create_schema(
    catalog_id:uuid.UUID,
    payload:SchemaCreate,
    session:Session=Depends(get_db)
)->Schema:
    try:
        return schema_service.create_schema(
            session,
            catalog_id=catalog_id,
            payload=payload
            )

    except  SchemaAlreadyExistsError as e:
        raise  HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(e)
        )
    except CatalogNotFoundError as e:
        raise  HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e)
        )




@router.get("/catalogs/{catalog_id}/schemas",
            response_model=list[SchemaResponse],
            )
def list_catalog_schemas(catalog_id:uuid.UUID,session:Session=Depends(get_db)):
    if session.get(Catalog,catalog_id) is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Catalog '{catalog_id}' not found."
        )

    return schema_service.list_schemas(session=session,catalog_id=catalog_id)




@router.get("/schemas/{schema_id}",response_model=SchemaResponse)
def get_schema(schema_id:uuid.UUID,session:Session=Depends(get_db)):
    schema=schema_service.get_schema(session,schema_id=schema_id)
    if schema is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Schema '{schema_id}' not found"
        )
    return schema


@router.patch("/schemas/{schema_id}",response_model=SchemaResponse)
def udpate_schema(schema_id:uuid.UUID,payload:SchemaUpdate,session:Session=Depends(get_db)):
    schema=schema_service.get_schema(session,schema_id=schema_id)
    if schema is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Schema '{schema_id}' not found"
        )
    try:
        return schema_service.update_schema(session,schema=schema,payload=payload)
    except SchemaAlreadyExistsError as e:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(e)
        ) from e



@router.delete(
    "/schemas/{schema_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def delete_catalog_schema(
    schema_id:uuid.UUID,
    session:Session= Depends(get_db)
):
    schema=get_schema(schema_id,session)
    if schema is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Schema '{schema_id}' not found"
        )
    schema_service.delete_schema(session,schema)
    return Response(status_code=status.HTTP_204_NO_CONTENT)