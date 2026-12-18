import datetime
import uuid
from homelake_catalog.db.base import Base
from sqlalchemy import Uuid,Text,func,String,UniqueConstraint,ForeignKey,DateTime
from sqlalchemy.orm import Mapped,mapped_column,relationship


class Schema(Base):
    __tablename__="schemas"
    __table_args__=(
        UniqueConstraint("catalog_id",'name'),
    )


    id:Mapped[uuid.UUID]=mapped_column(
        Uuid,
        primary_key=True,
        default=uuid.uuid4
    )


    catalog_id:Mapped[uuid.UUID]=mapped_column(
        Uuid,
        ForeignKey('homelake_catalog.catalogs.id',ondelete="CASCADE"),
        nullable=False
    )

    name :Mapped[str]=mapped_column(
        String(128),
        nullable=False
    )

    description:Mapped[str|None]=mapped_column(
        Text,
        nullable=True
    )
    created_at: Mapped[datetime.datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )

    updated_at: Mapped[datetime.datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False,
    )

    catalog:Mapped["Catalog"]=relationship(
        back_populates="schemas"
    )
    tables: Mapped[list["Table"]] = relationship(
        back_populates="schema",
        cascade="all, delete-orphan",
    )


    def __repr__(self) -> str:
        return f"Schema(id={self.id!r}, name={self.name!r})"