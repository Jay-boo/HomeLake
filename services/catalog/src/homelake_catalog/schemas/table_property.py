from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field
from pydantic import field_validator
import uuid

class TablePropertyResponse(BaseModel):
    model_config= ConfigDict(from_attributes=True)

    id:uuid.UUID
    table_id:uuid.UUID
    key:str
    value:str