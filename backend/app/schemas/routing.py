from pydantic import BaseModel, Field
from typing import Optional


class RoutingBase(BaseModel):
    product_id: int
    operation_id: int
    sequence: int = Field(..., ge=1)


class RoutingCreate(RoutingBase):
    pass


class RoutingUpdate(BaseModel):
    product_id: Optional[int] = None
    operation_id: Optional[int] = None
    sequence: Optional[int] = Field(None, ge=1)


class RoutingResponse(RoutingBase):
    id: int

    class Config:
        from_attributes = True
