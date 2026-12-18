
from datetime import datetime
from pydantic import BaseModel, ConfigDict
import uuid



class StorageLocationResponse(BaseModel):
    model_config= ConfigDict(from_attributes=True)
    id:uuid.UUID
    name: str 
    provider: str
    endpoint:str
    bucket:str
    base_path: str
    is_default:bool
    created_at: datetime