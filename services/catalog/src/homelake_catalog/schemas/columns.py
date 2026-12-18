from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field
from pydantic import field_validator
import uuid

class ColumnResponse(BaseModel):
    model_config= ConfigDict(from_attributes=True)
    id:uuid.UUID
    table_id:uuid.UUID
    name:str
    data_type:str
    ordinal_position:int
    nullable:bool
    comment:str|None=None