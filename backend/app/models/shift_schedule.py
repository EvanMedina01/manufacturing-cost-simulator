from sqlalchemy import Column, Integer, String, Float, Text, DateTime
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from ..core.database import Base


class ShiftSchedule(Base):
    __tablename__ = "shift_schedules"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(200), nullable=False)
    description = Column(Text, nullable=True)

    shifts_per_day = Column(Integer, default=1)
    hours_per_shift = Column(Float, default=8.0)
    days_per_week = Column(Integer, default=5)

    breaks_minutes_per_shift = Column(Float, default=30.0)

    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    scenarios = relationship("Scenario", back_populates="shift_schedule")
