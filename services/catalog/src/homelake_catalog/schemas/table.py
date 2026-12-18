
from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field
from pydantic import field_validator
import uuid


class TableBase(BaseModel):
    name: str=Field(
        min_length=1,
        max_length=255,
        description='Table name'
    )
    table_type:str=Field(
        description="MANAGED or external"
    )

    data_format:str=Field(
        description="Data format, for example DELTA or PARQUET"
    )

    storage_path:str=Field(
        min_length=1,
        description="Physical storage location of the table"
    )
    description: str |None=  None
    owner:str |None= Field(default=None,max_length=255)


    @field_validator('name','table_type','data_format','storage_path')
    @classmethod
    def validate_required_string(cls,value_name:str):
        if not value_name.strip():
            raise ValueError("Value cannot be empty or whitespace.")
        return value_name



class TableCreate(TableBase):
    storage_location_id:uuid.UUID


class TableUpdate(BaseModel):
    name:str |None=Field(
        default=None,
        min_length=1,
        max_length=255,
        description="New Table name"
    )

    description:str|None=Field(
        default=None,
        description="New catalog description"
    )
    owner: str | None= Field(
        default=None,
        max_length=255
    )

    @field_validator("name", mode="before")
    @classmethod
    def validate_name(cls, value):
        if value is None:
            raise ValueError("Table name cannot be null.")

        if isinstance(value, str) and not value.strip():
            raise ValueError("Catalog name cannot be empty or whitespace.")

        return value

class TableResponse(TableBase):
    model_config= ConfigDict(from_attributes=True)
    id:uuid.UUID
    schema_id: uuid.UUID
    storage_location_id:uuid.UUID
    created_at: datetime
    updated_at:datetime