import uuid
from sqlalchemy.orm import Session
from sqlalchemy import select
from homelake_catalog.models.table import Table
from homelake_catalog.models.table_property import TableProperty
from homelake_catalog.core.exceptions import  TableNotFoundError



def list_table_properties(session:Session,table_id:uuid.UUID)->list[TableProperty]:
    table=session.get(Table,table_id)
    if table is None:
        raise TableNotFoundError(
            f"table {table_id} not found"
        )
    statement = (
        select(TableProperty)
            .where(TableProperty.table_id==table_id)
            .order_by(TableProperty.key)
    )
    return list(session.scalars(statement).all())

def get_table_property(session:Session,table_property_id:uuid.UUID)->TableProperty|None:
    return session.get(TableProperty,table_property_id)