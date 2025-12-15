from sqlalchemy import Column, Integer, String, Float, ForeignKey, Text
from sqlalchemy.orm import relationship
from ..core.database import Base


class BOMItem(Base):
    __tablename__ = "bom_items"

    id = Column(Integer, primary_key=True, index=True)
    product_id = Column(Integer, ForeignKey("products.id"), nullable=False)
    component_code = Column(String(50), nullable=False)
    component_name = Column(String(200), nullable=False)
    quantity = Column(Float, nullable=False)
    unit_of_measure = Column(String(20), default="units")
    unit_cost = Column(Float, nullable=False)
    notes = Column(Text, nullable=True)

    product = relationship("Product", back_populates="bom_items")
