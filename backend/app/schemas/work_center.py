from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


class WorkCenterBase(BaseModel):
    code: str = Field(..., max_length=50)
    name: str = Field(..., max_length=200)
    description: Optional[str] = None
    labor_rate_per_hour: float = Field(..., ge=0)
    overhead_rate_per_hour: float = Field(default=0.0, ge=0)
    availability_factor: float = Field(default=0.85, ge=0, le=1)


class WorkCenterCreate(WorkCenterBase):
    pass


class WorkCenterUpdate(BaseModel):
    code: Optional[str] = Field(None, max_length=50)
    name: Optional[str] = Field(None, max_length=200)
    description: Optional[str] = None
    labor_rate_per_hour: Optional[float] = Field(None, ge=0)
    overhead_rate_per_hour: Optional[float] = Field(None, ge=0)
    availability_factor: Optional[float] = Field(None, ge=0, le=1)


class WorkCenterResponse(WorkCenterBase):
    id: int
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True
