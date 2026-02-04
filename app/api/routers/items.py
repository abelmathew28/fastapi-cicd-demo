from datetime import datetime
from typing import List

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

router = APIRouter(tags=["items"])


class Item(BaseModel):
    id: int
    name: str = Field(min_length=2, max_length=50)
    created_at: datetime


class ItemCreate(BaseModel):
    name: str = Field(min_length=2, max_length=50)


_ITEMS: List[Item] = [
    Item(id=1, name="sample", created_at=datetime.utcnow()),
]


@router.get("/items", response_model=List[Item])
def list_items() -> List[Item]:
    return _ITEMS


@router.get("/items/{item_id}", response_model=Item)
def get_item(item_id: int) -> Item:
    for item in _ITEMS:
        if item.id == item_id:
            return item
    raise HTTPException(status_code=404, detail="Item not found")


@router.post("/items", response_model=Item, status_code=201)
def create_item(payload: ItemCreate) -> Item:
    next_id = max(item.id for item in _ITEMS) + 1 if _ITEMS else 1
    item = Item(id=next_id, name=payload.name, created_at=datetime.utcnow())
    _ITEMS.append(item)
    return item
