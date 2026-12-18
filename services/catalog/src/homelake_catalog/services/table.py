import uuid
from sqlalchemy.orm import Session
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from homelake_catalog.models.schema import Schema
from homelake_catalog.models.catalog import Catalog
from homelake_catalog.models.table import Table
from homelake_catalog.models.storage_location import StorageLocation
from homelake_catalog.schemas.table import TableCreate,TableUpdate
from homelake_catalog.core.exceptions import SchemaNotFoundError,StorageLocationNotFoundError,TableAlreadyExistsError

def create_table(session:Session,schema_id:uuid.UUID,payload:TableCreate)->Table:
    schema= session.get(Schema,schema_id)
    if schema is None:
        raise SchemaNotFoundError(
             f"Catalog '{schema_id}' not found."
        )
    storage_location=session.get(
        StorageLocation,
        payload.storage_location_id
    )
    if storage_location is None:
        raise StorageLocationNotFoundError(
            f"Storagelocation '{payload.storage_location_id}' not found"
        )

    table=Table(
        schema_id=schema.id,
        storage_location_id=storage_location.id,
        name=payload.name,
        table_type=payload.table_type,
        data_format= payload.data_format,
        storage_path=payload.storage_path,
        description=payload.description,
        owner=payload.owner
    )

    try:
        session.add(table)
        session.commit()
        session.refresh(table)
        return table
    except IntegrityError as e:
        session.rollback()
        if (
             getattr(e.orig, "sqlstate", None) == "23505"
             or getattr(e.orig,'pgcode',None)=="23505"
            ):
            raise TableAlreadyExistsError(
                f"Table '{payload.name}' already exists"
                f"in schema '{schema.name}' ."
            ) from e

        raise



def  list_tables(session:Session,schema_id:uuid.UUID)->list[Table]:
    statement=(
         select(Table)
            .where(Table.schema_id==schema_id)
            .order_by(Table.name)
    )
    return list(session.scalars(statement).all())


def get_table(session:Session,table_id:uuid.UUID)->Table|None:
    return session.get(Table,table_id)


def update_table(
        session: Session,
        table:Table,
        payload:TableUpdate
        )->Table:
    update_data=payload.model_dump(exclude_unset=True)
    for field,value in update_data.items():
        setattr(table,field,value)
    try: 
        session.commit()
        session.refresh(table)
        return table
    except IntegrityError as e:
        session.rollback()
        if (
            getattr(e.orig,"sqlstate",None)=="23505"
            or getattr(e.orig,"pgcode",None)=="23505"
        ):
            raise TableAlreadyExistsError(
                f"table '{table.name}' already exists"
                f"in this schema"
            ) from e
        raise



def delete_table(session:Session,table:Table)->None:
    session.delete(table)
    session.commit()

