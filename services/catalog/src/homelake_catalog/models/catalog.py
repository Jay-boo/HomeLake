import uuid
import datetime
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import DateTime,String,Text,Uuid,func

from homelake_catalog.db.base import Base

class Catalog(Base):
    __tablename__="catalogs"
    id: Mapped[uuid.UUID]= mapped_column(
        Uuid,
        primary_key=True,
        default=uuid.uuid4
    )
    name: Mapped[str]= mapped_column(
        String(128),
        nullable=False,
        unique=True
    )
    description: Mapped[str|None]=mapped_column(
        Text,
        nullable=True
    )

    created_at:Mapped[datetime.datetime]=mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )
    updated_at:Mapped[datetime.datetime]=mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False
    )
    schemas:Mapped[list["Schema"]]=relationship(
        back_populates="catalog",
        cascade="all, delete-orphan"
    )

    def __repr__(self) -> str:
        return f"Catalog(id={self.id!r},name={self.name!r})"