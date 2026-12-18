
import uuid
from datetime import datetime

from sqlalchemy import (
    DateTime,
    ForeignKey,
    String,
    Text,
    UniqueConstraint,
    Uuid,
    func,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from homelake_catalog.db.base import Base


class Table(Base):
    __tablename__ = "tables"

    __table_args__ = (
        UniqueConstraint("schema_id", "name"),
    )

    id: Mapped[uuid.UUID] = mapped_column(
        Uuid,
        primary_key=True,
        default=uuid.uuid4,
    )

    schema_id: Mapped[uuid.UUID] = mapped_column(
        Uuid,
        ForeignKey("homelake_catalog.schemas.id", ondelete="CASCADE"),
        nullable=False,
    )

    storage_location_id: Mapped[uuid.UUID] = mapped_column(
        Uuid,
        ForeignKey(
            "homelake_catalog.storage_locations.id",
            ondelete="RESTRICT",
        ),
        nullable=False,
    )

    name: Mapped[str] = mapped_column(
        String(128),
        nullable=False,
    )

    table_type: Mapped[str] = mapped_column(
        String(16),
        nullable=False,
    )

    data_format: Mapped[str] = mapped_column(
        String(16),
        nullable=False,
    )

    storage_path: Mapped[str] = mapped_column(
        String(1024),
        nullable=False,
    )

    description: Mapped[str | None] = mapped_column(
        Text,
        nullable=True,
    )

    owner: Mapped[str | None] = mapped_column(
        String(128),
        nullable=True,
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False,
    )

    schema: Mapped["Schema"] = relationship(
        back_populates="tables",
    )

    storage_location: Mapped["StorageLocation"] = relationship(
        back_populates="tables",
    )

    columns: Mapped[list["Column"]] = relationship(
        back_populates="table",
        cascade="all, delete-orphan",
    )

    properties: Mapped[list["TableProperty"]] = relationship(
        back_populates="table",
        cascade="all, delete-orphan",
    )

    def __repr__(self) -> str:
        return f"Table(id={self.id!r}, name={self.name!r})"
