from sqlalchemy import Column, Integer, ForeignKey
from sqlalchemy.orm import relationship
from ..core.database import Base


class Routing(Base):
    __tablename__ = "routings"

    id = Column(Integer, primary_key=True, index=True)
    product_id = Column(Integer, ForeignKey("products.id"), nullable=False)
    operation_id = Column(Integer, ForeignKey("operations.id"), nullable=False)
    sequence = Column(Integer, nullable=False)

    product = relationship("Product", back_populates="routings")
    operation = relationship("Operation", back_populates="routings")
