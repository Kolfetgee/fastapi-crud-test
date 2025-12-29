from typing import Optional
from pydantic import BaseModel, Field


class ItemBase(BaseModel):
    name: str = Field(..., example="Laptop")
    description: Optional[str] = Field(None, example="Work laptop")
    price: float = Field(..., gt=0, example=999.99)
    is_active: bool = Field(default=True)


class ItemCreate(ItemBase):
    pass


class ItemUpdate(BaseModel):
    name: Optional[str] = Field(None, example="Updated name")
    description: Optional[str] = Field(None, example="Updated description")
    price: Optional[float] = Field(None, gt=0, example=1099.99)
    is_active: Optional[bool] = None


class Item(ItemBase):
    id: int
