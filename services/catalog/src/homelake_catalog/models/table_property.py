
import uuid

from sqlalchemy import (
    ForeignKey,
    String,
    Text,
    UniqueConstraint,
    Uuid,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from homelake_catalog.db.base import Base


class TableProperty(Base):
    __tablename__ = "table_properties"

    __table_args__ = (
        UniqueConstraint("table_id", "key"),
    )

    id: Mapped[uuid.UUID] = mapped_column(
        Uuid,
        primary_key=True,
        default=uuid.uuid4,
    )

    table_id: Mapped[uuid.UUID] = mapped_column(
        Uuid,
        ForeignKey("homelake_catalog.tables.id", ondelete="CASCADE"),
        nullable=False,
    )

    key: Mapped[str] = mapped_column(
        String(128),
        nullable=False,
    )

    value: Mapped[str] = mapped_column(
        Text,
        nullable=False,
    )

    table: Mapped["Table"] = relationship(
        back_populates="properties",
    )

    def __repr__(self) -> str:
        return (
            f"TableProperty(table_id={self.table_id!r}, "
            f"key={self.key!r}, value={self.value!r})"
        )
