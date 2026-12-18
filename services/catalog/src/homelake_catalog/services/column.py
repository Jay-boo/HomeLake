import uuid
from sqlalchemy.orm import Session
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from homelake_catalog.models.column import Column
from homelake_catalog.models.table import Table
from homelake_catalog.core.exceptions import  TableNotFoundError

def list_column(session:Session,table_id:uuid.UUID)->list[Column]:
    table=session.get(Table,table_id)
    if table is None:
        raise TableNotFoundError(
            f"Table '{table_id}' not found."
        )
    statement=(
        select(Column)
            .where(Column.table_id==table_id)
            .order_by(Column.ordinal_position)
    )
    return list(session.scalars(statement).all())


def get_column(session:Session,column_id:uuid.UUID)->Column|None:
    return session.get(Column,column_id)




