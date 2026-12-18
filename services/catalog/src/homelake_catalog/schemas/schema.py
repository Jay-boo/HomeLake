from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field
from pydantic import field_validator
import uuid


class SchemaBase(BaseModel):
    name: str=Field(
        min_length=1,
        max_length=128,
        description='Schema name'
    )
    description: str |None= Field(
        default=None,
        description="Optional schema description"
    )


    @field_validator('name')
    @classmethod
    def validate_name(cls,value_name:str):
        if not value_name.strip():
            raise ValueError("Schema name cannot be empty or whitespace.")
        return value_name



class SchemaCreate(SchemaBase):
    pass

class SchemaUpdate(BaseModel):
    name:str |None=Field(
        default=None,
        min_length=1,
        max_length=255,
        description="New catalog name"
    )

    description:str|None=Field(
        default=None,
        description="New catalog description"
    )

    @field_validator("name", mode="before")
    @classmethod
    def validate_name(cls, value):
        if value is None:
            raise ValueError("Catalog name cannot be null.")

        if isinstance(value, str) and not value.strip():
            raise ValueError("Catalog name cannot be empty or whitespace.")

        return value

class SchemaResponse(SchemaBase):
    model_config= ConfigDict(from_attributes=True)
    id:uuid.UUID
    catalog_id: uuid.UUID
    created_at: datetime
    updated_at:datetime