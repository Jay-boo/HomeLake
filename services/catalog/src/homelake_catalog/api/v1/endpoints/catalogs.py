from fastapi import APIRouter,status,Depends,HTTPException,Response
import uuid
from homelake_catalog.schemas.catalog import CatalogResponse, CatalogCreate,CatalogUpdate
from homelake_catalog.services import catalog as catalog_service
from homelake_catalog.models.catalog import Catalog
from homelake_catalog.core.exceptions import CatalogAlreadyExistsError
from sqlalchemy.orm import Session
from homelake_catalog.db.dependencies import get_db


router=APIRouter(prefix="/catalogs",tags=['Catalogs'])

@router.post(
    "",
    response_model=CatalogResponse,
    status_code=status.HTTP_201_CREATED
)
def create_catalog(
    payload:CatalogCreate,
    session: Session=Depends(get_db)
    )->Catalog:
    try:
        return catalog_service.create_catalog(session=session,payload=payload)
    except CatalogAlreadyExistsError as e:
        raise HTTPException(
        status_code=status.HTTP_409_CONFLICT,
        detail=str(e),
    ) from e


@router.get("",response_model=list[CatalogResponse])
def list_catalogs(session:Session=Depends(get_db))->list[Catalog]:
    return catalog_service.list_catalogs(session)


@router.get("/{catalog_id}",response_model=CatalogResponse)
def get_catalog(
    catalog_id:uuid.UUID,
    session:Session=Depends(get_db)
                ):
    catalog=catalog_service.get_catalog(session,catalog_id=catalog_id)
    if catalog is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Catalog not found"
        )
    return catalog

@router.patch("/{catalog_id}",response_model=CatalogResponse)
def update_catalog(
    catalog_id:uuid.UUID,
    payload:CatalogUpdate,
    session:Session=Depends(get_db)
)->Catalog:
    catalog=catalog_service.get_catalog(session,catalog_id=catalog_id)
    if catalog is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Catalog not found"
        )
    try:
        return catalog_service.update_catalog(session,catalog=catalog,payload=payload)
    except CatalogAlreadyExistsError as e:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(e)
        )

@router.delete(
    "/{catalog_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def delete_catalog(
    catalog_id:uuid.UUID,
    session:Session=Depends(get_db)
):
    catalog=catalog_service.get_catalog(session,catalog_id=catalog_id)
    if catalog is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Catalog not found"
        )
    catalog_service.delete_catalog(session,catalog=catalog)
    return Response(status_code=status.HTTP_204_NO_CONTENT)