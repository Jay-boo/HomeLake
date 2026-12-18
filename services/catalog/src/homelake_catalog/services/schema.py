import uuid
from sqlalchemy.orm import Session
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from homelake_catalog.models.schema import Schema
from homelake_catalog.models.catalog import Catalog
from homelake_catalog.schemas.schema import SchemaCreate,SchemaUpdate
from homelake_catalog.core.exceptions import CatalogNotFoundError,SchemaAlreadyExistsError

def create_schema(session:Session,catalog_id:uuid.UUID,payload:SchemaCreate)->Schema:
    catalog= session.get(Catalog,catalog_id)
    if catalog is None:
        raise CatalogNotFoundError(
             f"Catalog '{catalog_id}' not found."
        )
    schema=Schema(
         catalog_id=catalog.id,
         name=payload.name,
         description=payload.description
    )



    try:
        session.add(schema)
        session.commit()
        session.refresh(schema)
        return schema
    except IntegrityError as e:
        session.rollback()
        if (
             getattr(e.orig, "sqlstate", None) == "23505"
             or getattr(e.orig,'pgcode',None)=="23505"
            ):
            raise SchemaAlreadyExistsError(
                f"Schema '{payload.name}' already exists"
                f"in catalog '{catalog.name}' ."
            ) from e

        raise



def  list_schemas(session:Session,catalog_id:uuid.UUID)->list[Schema]:
    statement=(
         select(Schema)
            .where(Schema.catalog_id==catalog_id)
            .order_by(Schema.name)
    )
    return list(session.scalars(statement).all())


def get_schema(session:Session,schema_id:uuid.UUID)->Schema|None:
    return session.get(Schema,schema_id)


def update_schema(
        session: Session,
        schema:Schema,
        payload:SchemaUpdate
        )->Schema:
    update_data=payload.model_dump(exclude_unset=True)
    for field,value in update_data.items():
        setattr(schema,field,value)
    try: 
        session.commit()
        session.refresh(schema)
        return schema
    except IntegrityError as e:
        session.rollback()
        if (
            getattr(e.orig,"sqlstate",None)=="23505"
            or getattr(e.orig,"pgcode",None)=="23505"
        ):
            raise SchemaAlreadyExistsError(
                f"Schema '{schema.name}' already exists"
                f"in this catalog"
            ) from e
        raise



def delete_schema(session:Session,schema:Schema)->None:
    session.delete(schema)
    session.commit()

