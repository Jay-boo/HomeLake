
import uuid

from sqlalchemy import (
    Boolean,
    CheckConstraint,
    ForeignKey,
    Integer,
    String,
    Text,
    UniqueConstraint,
    Uuid,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from homelake_catalog.db.base import Base


class Column(Base):
    __tablename__ = "columns"

    __table_args__ = (
        UniqueConstraint("table_id", "name"),
        UniqueConstraint("table_id", "ordinal_position"),
        CheckConstraint("ordinal_position > 0", name="positive_ordinal_position"),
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

    name: Mapped[str] = mapped_column(
        String(128),
        nullable=False,
    )

    data_type: Mapped[str] = mapped_column(
        String(128),
        nullable=False,
    )

    ordinal_position: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
    )

    nullable: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        default=True,
    )

    comment: Mapped[str | None] = mapped_column(
        Text,
        nullable=True,
    )

    table: Mapped["Table"] = relationship(
        back_populates="columns",
    )

    def __repr__(self) -> str:
        return (
            f"Column(id={self.id!r}, "
            f"name={self.name!r}, "
            f"position={self.ordinal_position})"
        )
