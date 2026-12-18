import uuid
from datetime import datetime

from sqlalchemy import (
    Boolean,
    DateTime,
    String,
    Uuid,
    func,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from homelake_catalog.db.base import Base


class StorageLocation(Base):
    __tablename__= "storage_locations"
    id:Mapped[uuid.UUID]=mapped_column(
        Uuid,
        primary_key=True,
        default=uuid.uuid4
    )
    name:Mapped[str]=mapped_column(
        String(128),
        nullable=False,
        unique=True
    )
    provider:Mapped[str]=mapped_column(
        String(32),
        nullable=False,
        default="MINIO"
    )
    endpoint:Mapped[str]=mapped_column(
        String(255),
        nullable=False
    )

    bucket:Mapped[str]=mapped_column(
        String(128),
        nullable=False
    )

    base_path:Mapped[str]= mapped_column(
        String(512),
        nullable=False,
        default=""
    )
    is_default:Mapped[bool]=mapped_column(
        Boolean,
        nullable=False,
        default=False
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )

    tables: Mapped[list["Table"]] = relationship(
        back_populates="storage_location",
    )

    def __repr__(self) -> str:
        return f"StorageLocation(id={self.id!r}, name={self.name!r})"

