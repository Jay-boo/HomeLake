import uuid
from sqlalchemy.orm import Session
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from homelake_catalog.models.catalog import Catalog
from homelake_catalog.schemas.catalog import CatalogCreate, CatalogUpdate
from homelake_catalog.core.exceptions import CatalogAlreadyExistsError

def create_catalog(session:Session,payload:CatalogCreate)->Catalog:
    catalog=Catalog(
        name=payload.name,
        description=payload.description
    )
    session.add(catalog)
    try:
        session.commit()
        session.refresh(catalog)
        return catalog
    except IntegrityError as e:
        session.rollback()
        if getattr(e.orig, "sqlstate", None) == "23505":
            raise CatalogAlreadyExistsError(
                f"Catalog '{payload.name}' already exists."
            ) from e

        raise



def  list_catalogs(session:Session)->list[Catalog]:
    catalogs=select(Catalog).order_by(Catalog.name)
    return list(session.scalars(catalogs).all())


def get_catalog(session:Session,catalog_id:uuid.UUID)->Catalog|None:
    return session.get(Catalog,catalog_id)


def update_catalog(
        session: Session,
        catalog:Catalog,
        payload:CatalogUpdate
        )->Catalog:
    update_data=payload.model_dump(exclude_unset=True)
    for field,value in update_data.items():
        setattr(catalog,field,value)
    try:
        session.commit()
        session.refresh(catalog)
        return catalog
    except IntegrityError as e:
        session.rollback()
        if getattr(e.orig,"sqlstate",None)=="23505":
            raise CatalogAlreadyExistsError(
                f"Catalog '{catalog.name}' already exists."
            ) from e
        raise


def delete_catalog(session:Session,catalog:Catalog)->None:
    session.delete(catalog)
    session.commit()

