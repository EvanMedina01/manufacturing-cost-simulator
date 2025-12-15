from sqlalchemy import Column, Integer, String, Float, ForeignKey, Text, DateTime, JSON
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from ..core.database import Base


class Scenario(Base):
    __tablename__ = "scenarios"

    id = Column(Integer, primary_key=True, index=True)
    product_id = Column(Integer, ForeignKey("products.id"), nullable=False)
    shift_schedule_id = Column(Integer, ForeignKey("shift_schedules.id"), nullable=True)

    name = Column(String(200), nullable=False)
    description = Column(Text, nullable=True)

    demand_quantity = Column(Float, nullable=False)
    lot_size = Column(Float, nullable=False)

    results = Column(JSON, nullable=True)

    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    product = relationship("Product", back_populates="scenarios")
    shift_schedule = relationship("ShiftSchedule", back_populates="scenarios")
