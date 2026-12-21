from typing import Dict, List, Optional
from app.schemas import Item, ItemCreate, ItemUpdate


class ItemStorage:
    def __init__(self) -> None:
        self._items: Dict[int, Item] = {}
        self._next_id: int = 1

    def list_items(self) -> List[Item]:
        return list(self._items.values())

    def get_item(self, item_id: int) -> Optional[Item]:
        return self._items.get(item_id)

    def create_item(self, data: ItemCreate) -> Item:
        item = Item(
            id=self._next_id,
            **data.model_dump()
        )
        self._items[self._next_id] = item
        self._next_id += 1
        return item

    def update_item(self, item_id: int, data: ItemUpdate) -> Optional[Item]:
        item = self._items.get(item_id)
        if not item:
            return None

        update_data = data.model_dump(exclude_unset=True)
        updated_item = Item.model_validate({**item.model_dump(), **update_data})
        self._items[item_id] = updated_item
        return updated_item

    def delete_item(self, item_id: int) -> bool:
        return self._items.pop(item_id, None) is not None


storage = ItemStorage()
