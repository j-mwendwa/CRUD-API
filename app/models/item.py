"""Item database model."""
from sqlalchemy import Column, DateTime, Integer, String, Text, func

from app.db import Base


class Item(Base):
    """Item ORM model."""

    __tablename__ = "items"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255), index=True, nullable=False)
    description = Column(Text, nullable=True)
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())

    def __repr__(self) -> str:
        """String representation."""
        return f"<Item(id={self.id}, title={self.title!r})>"
