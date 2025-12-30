from typing import List, Optional

from fastapi import APIRouter, HTTPException, status, Query
from app.schemas import Item, ItemCreate, ItemUpdate
from app.storage import storage

router = APIRouter(
    prefix="/items",
    tags=["Items"]
)


@router.get(
    "/",
    response_model=List[Item],
    summary="Get list of items",
    description="Returns a list of items with optional filtering and pagination"
)
def list_items(
    limit: Optional[int] = Query(
        None, gt=0, description="Limit number of items"
    ),
    offset: Optional[int] = Query(
        None, ge=0, description="Number of items to skip"
    ),
    is_active: Optional[bool] = Query(
        None, description="Filter by active status"
    ),
):
    items = storage.list_items()

    if is_active is not None:
        items = [item for item in items if item.is_active == is_active]

    if offset:
        items = items[offset:]

    if limit:
        items = items[:limit]

    return items



@router.get(
    "/{item_id}",
    response_model=Item,
    summary="Get item by id",
    description="Returns a single item by its ID"
)
def get_item(item_id: int):
    item = storage.get_item(item_id)
    if not item:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Item not found"
        )
    return item


@router.post(
    "/",
    response_model=Item,
    status_code=status.HTTP_201_CREATED,
    summary="Create item",
    description= "Creates a new item"
)
def create_item(data: ItemCreate):
    return storage.create_item(data)


@router.put(
    "/{item_id}",
    response_model=Item,
    summary="Update item",
    description="Updates an existing item by its ID"
)
def update_item(item_id: int, data: ItemUpdate):
    item = storage.update_item(item_id, data)
    if not item:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Item not found"
        )
    return item


@router.delete(
    "/{item_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Delete item",
    description="Deletes an item by its ID"
)
def delete_item(item_id: int):
    deleted = storage.delete_item(item_id)
    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Item not found"
        )
