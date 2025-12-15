from pydantic import BaseModel, Field
from typing import Optional


class BOMItemBase(BaseModel):
    component_code: str = Field(..., max_length=50)
    component_name: str = Field(..., max_length=200)
    quantity: float = Field(..., gt=0)
    unit_of_measure: str = Field(default="units", max_length=20)
    unit_cost: float = Field(..., ge=0)
    notes: Optional[str] = None


class BOMItemCreate(BOMItemBase):
    product_id: int


class BOMItemUpdate(BaseModel):
    component_code: Optional[str] = Field(None, max_length=50)
    component_name: Optional[str] = Field(None, max_length=200)
    quantity: Optional[float] = Field(None, gt=0)
    unit_of_measure: Optional[str] = Field(None, max_length=20)
    unit_cost: Optional[float] = Field(None, ge=0)
    notes: Optional[str] = None


class BOMItemResponse(BOMItemBase):
    id: int
    product_id: int

    class Config:
        from_attributes = True
