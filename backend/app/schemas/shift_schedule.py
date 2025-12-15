from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


class ShiftScheduleBase(BaseModel):
    name: str = Field(..., max_length=200)
    description: Optional[str] = None
    shifts_per_day: int = Field(default=1, ge=1, le=3)
    hours_per_shift: float = Field(default=8.0, gt=0, le=24)
    days_per_week: int = Field(default=5, ge=1, le=7)
    breaks_minutes_per_shift: float = Field(default=30.0, ge=0)


class ShiftScheduleCreate(ShiftScheduleBase):
    pass


class ShiftScheduleUpdate(BaseModel):
    name: Optional[str] = Field(None, max_length=200)
    description: Optional[str] = None
    shifts_per_day: Optional[int] = Field(None, ge=1, le=3)
    hours_per_shift: Optional[float] = Field(None, gt=0, le=24)
    days_per_week: Optional[int] = Field(None, ge=1, le=7)
    breaks_minutes_per_shift: Optional[float] = Field(None, ge=0)


class ShiftScheduleResponse(ShiftScheduleBase):
    id: int
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True
