"""Item service layer."""
from typing import List, Optional

from sqlalchemy.orm import Session

from app.crud.item import create_item, delete_item, get_item, get_items, update_item
from app.models import Item
from app.schemas.item import ItemCreate, ItemUpdate


class ItemService:
    """Item service for business logic."""

    @staticmethod
    def get_item(db: Session, item_id: int) -> Optional[Item]:
        """Retrieve item by ID."""
        return get_item(db, item_id)

    @staticmethod
    def get_items(db: Session, skip: int = 0, limit: int = 10) -> List[Item]:
        """Retrieve list of items."""
        return get_items(db, skip, limit)

    @staticmethod
    def create_item(db: Session, item: ItemCreate) -> Item:
        """Create new item."""
        return create_item(db, item)

    @staticmethod
    def update_item(db: Session, item_id: int, item: ItemUpdate) -> Optional[Item]:
        """Update existing item."""
        return update_item(db, item_id, item)

    @staticmethod
    def delete_item(db: Session, item_id: int) -> bool:
        """Delete item."""
        return delete_item(db, item_id)
