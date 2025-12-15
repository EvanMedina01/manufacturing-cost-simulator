from sqlalchemy import Column, Integer, String, Float, ForeignKey, Text
from sqlalchemy.orm import relationship
from ..core.database import Base


class Operation(Base):
    __tablename__ = "operations"

    id = Column(Integer, primary_key=True, index=True)
    code = Column(String(50), unique=True, index=True, nullable=False)
    name = Column(String(200), nullable=False)
    description = Column(Text, nullable=True)

    work_center_id = Column(Integer, ForeignKey("work_centers.id"), nullable=False)

    standard_time_minutes = Column(Float, nullable=False)
    setup_time_minutes = Column(Float, default=0.0)
    scrap_rate = Column(Float, default=0.0)

    work_center = relationship("WorkCenter", back_populates="operations")
    routings = relationship("Routing", back_populates="operation")
