from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field
from pydantic import field_validator
import uuid


class CatalogBase(BaseModel):
    name: str=Field(
        min_length=1,
        max_length=255,
        description='Unique catalog name.'
    )
    description: str |None= Field(
        default=None,
        description="Optional catalog description"
    )


    @field_validator('name')
    @classmethod
    def validate_name(cls,value_name:str):
        if not value_name.strip():
            raise ValueError("Catalog name cannot be empty or whitespace.")
        return value_name



class CatalogCreate(CatalogBase):
    pass

class CatalogUpdate(BaseModel):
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

class CatalogResponse(CatalogBase):
    model_config= ConfigDict(from_attributes=True)
    id:uuid.UUID
    created_at: datetime
    updated_at:datetime