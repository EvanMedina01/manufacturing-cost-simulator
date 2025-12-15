from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from ..core.database import get_db
from ..models import Routing, Product, Operation
from ..schemas import RoutingCreate, RoutingUpdate, RoutingResponse

router = APIRouter(prefix="/routings", tags=["Routings"])


@router.post("/", response_model=RoutingResponse, status_code=201)
def create_routing(routing: RoutingCreate, db: Session = Depends(get_db)):
    product = db.query(Product).filter(Product.id == routing.product_id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")

    operation = db.query(Operation).filter(Operation.id == routing.operation_id).first()
    if not operation:
        raise HTTPException(status_code=404, detail="Operation not found")

    db_routing = Routing(**routing.model_dump())
    db.add(db_routing)
    db.commit()
    db.refresh(db_routing)
    return db_routing


@router.get("/", response_model=List[RoutingResponse])
def list_routings(product_id: int = None, skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    query = db.query(Routing)
    if product_id:
        query = query.filter(Routing.product_id == product_id)
    routings = query.order_by(Routing.sequence).offset(skip).limit(limit).all()
    return routings


@router.get("/{routing_id}", response_model=RoutingResponse)
def get_routing(routing_id: int, db: Session = Depends(get_db)):
    routing = db.query(Routing).filter(Routing.id == routing_id).first()
    if not routing:
        raise HTTPException(status_code=404, detail="Routing not found")
    return routing


@router.put("/{routing_id}", response_model=RoutingResponse)
def update_routing(routing_id: int, routing_update: RoutingUpdate, db: Session = Depends(get_db)):
    db_routing = db.query(Routing).filter(Routing.id == routing_id).first()
    if not db_routing:
        raise HTTPException(status_code=404, detail="Routing not found")

    update_data = routing_update.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_routing, field, value)

    db.commit()
    db.refresh(db_routing)
    return db_routing


@router.delete("/{routing_id}", status_code=204)
def delete_routing(routing_id: int, db: Session = Depends(get_db)):
    db_routing = db.query(Routing).filter(Routing.id == routing_id).first()
    if not db_routing:
        raise HTTPException(status_code=404, detail="Routing not found")

    db.delete(db_routing)
    db.commit()
    return None
