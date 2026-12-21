from typing import Annotated

from pydantic import BaseModel, Field, StringConstraints, model_validator


Name = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1)]
Price = Annotated[float, Field(gt=0, allow_inf_nan=False)]


class ItemBase(BaseModel):
    name: Name
    description: str | None = None
    price: Price
    is_active: bool = True


class ItemCreate(ItemBase):
    pass


class ItemUpdate(BaseModel):
    name: Name | None = None
    description: str | None = None
    price: Price | None = None
    is_active: bool | None = None

    @model_validator(mode="after")
    def check_required_values(self):
        for field in ("name", "price", "is_active"):
            if field in self.model_fields_set and getattr(self, field) is None:
                raise ValueError(f"{field} cannot be null")
        return self


class Item(ItemBase):
    id: int
