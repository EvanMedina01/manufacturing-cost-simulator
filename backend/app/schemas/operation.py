from pydantic import BaseModel, Field
from typing import Optional


class OperationBase(BaseModel):
    code: str = Field(..., max_length=50)
    name: str = Field(..., max_length=200)
    description: Optional[str] = None
    work_center_id: int
    standard_time_minutes: float = Field(..., gt=0)
    setup_time_minutes: float = Field(default=0.0, ge=0)
    scrap_rate: float = Field(default=0.0, ge=0, le=1)


class OperationCreate(OperationBase):
    pass


class OperationUpdate(BaseModel):
    code: Optional[str] = Field(None, max_length=50)
    name: Optional[str] = Field(None, max_length=200)
    description: Optional[str] = None
    work_center_id: Optional[int] = None
    standard_time_minutes: Optional[float] = Field(None, gt=0)
    setup_time_minutes: Optional[float] = Field(None, ge=0)
    scrap_rate: Optional[float] = Field(None, ge=0, le=1)


class OperationResponse(OperationBase):
    id: int

    class Config:
        from_attributes = True
