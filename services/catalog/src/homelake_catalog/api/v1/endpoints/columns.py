from fastapi import APIRouter,status,Depends, HTTPException, Response
from sqlalchemy.orm import Session
import uuid
from homelake_catalog.models.column import Column
from homelake_catalog.schemas.columns import ColumnResponse
from homelake_catalog.db.dependencies import get_db
from homelake_catalog.services import column as column_service
from homelake_catalog.core.exceptions import  TableNotFoundError

router= APIRouter(tags=["Columns"])

@router.get(
    "/tables/{table_id}/columns",
    response_model=list[ColumnResponse],
)
def list_columns(
    table_id:uuid.UUID,
    session:Session=Depends(get_db)
)->list[Column]:
    try: 
        return column_service.list_column(session,table_id=table_id)
    except TableNotFoundError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e)
        ) from e

   

@router.get(
    "/columns/{column_id}",
    response_model=ColumnResponse
)
def get_column(column_id:uuid.UUID,session:Session=Depends(get_db))->Column:
        column=column_service.get_column(session,column_id)
        if column is None:
            raise HTTPException(
                 status_code=status.HTTP_404_NOT_FOUND,
                 detail=f"Column {column_id} not found"
            )
        return column
                



# @router.get("/schemas/{schema_id}/tables",
#             response_model=list[TableResponse],
#             )
# def list_tables(schema_id:uuid.UUID,session:Session=Depends(get_db)):
#     if session.get(Schema,schema_id) is None:
#         raise HTTPException(
#             status_code=status.HTTP_404_NOT_FOUND,
#             detail=f"Schema '{schema_id}' not found."
#         )
#     return table_service.list_tables(session=session,schema_id=schema_id)




# @router.get("/tables/{table_id}",response_model=TableResponse)
# def get_table(table_id:uuid.UUID,session:Session=Depends(get_db)):
#     table=table_service.get_table(session,table_id=table_id)
#     if table is None:
#         raise HTTPException(
#             status_code=status.HTTP_404_NOT_FOUND,
#             detail=f"Table '{table_id}' not found"
#         )
#     return table


# @router.patch("/tables/{table_id}",response_model=TableResponse)
# def udpate_table(table_id:uuid.UUID,payload:TableUpdate,session:Session=Depends(get_db)):
#     table=table_service.get_table(session,table_id=table_id)
#     if table is None:
#         raise HTTPException(
#             status_code=status.HTTP_404_NOT_FOUND,
#             detail=f"Table '{table_id}' not found"
#         )
#     try:
#         return table_service.update_table(session,table=table,payload=payload)
#     except TableAlreadyExistsError as e:
#         raise HTTPException(
#             status_code=status.HTTP_409_CONFLICT,
#             detail=str(e)
#         ) from e



# @router.delete(
#     "/tables/{table_id}",
#     status_code=status.HTTP_204_NO_CONTENT
# )
# def delete_table(
#     table_id:uuid.UUID,
#     session:Session= Depends(get_db)
# ):
#     table=get_table(table_id,session)
#     if table is None:
#         raise HTTPException(
#             status_code=status.HTTP_404_NOT_FOUND,
#             detail=f"Schema '{table_id}' not found"
#         )
#     table_service.delete_table(session,table=table)
#     return Response(status_code=status.HTTP_204_NO_CONTENT)