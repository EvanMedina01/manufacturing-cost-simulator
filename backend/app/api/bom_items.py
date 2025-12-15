from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from ..core.database import get_db
from ..models import BOMItem, Product
from ..schemas import BOMItemCreate, BOMItemUpdate, BOMItemResponse

router = APIRouter(prefix="/bom-items", tags=["BOM Items"])


@router.post("/", response_model=BOMItemResponse, status_code=201)
def create_bom_item(bom_item: BOMItemCreate, db: Session = Depends(get_db)):
    product = db.query(Product).filter(Product.id == bom_item.product_id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")

    db_bom_item = BOMItem(**bom_item.model_dump())
    db.add(db_bom_item)
    db.commit()
    db.refresh(db_bom_item)
    return db_bom_item


@router.get("/", response_model=List[BOMItemResponse])
def list_bom_items(product_id: int = None, skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    query = db.query(BOMItem)
    if product_id:
        query = query.filter(BOMItem.product_id == product_id)
    bom_items = query.offset(skip).limit(limit).all()
    return bom_items


@router.get("/{bom_item_id}", response_model=BOMItemResponse)
def get_bom_item(bom_item_id: int, db: Session = Depends(get_db)):
    bom_item = db.query(BOMItem).filter(BOMItem.id == bom_item_id).first()
    if not bom_item:
        raise HTTPException(status_code=404, detail="BOM item not found")
    return bom_item


@router.put("/{bom_item_id}", response_model=BOMItemResponse)
def update_bom_item(bom_item_id: int, bom_item_update: BOMItemUpdate, db: Session = Depends(get_db)):
    db_bom_item = db.query(BOMItem).filter(BOMItem.id == bom_item_id).first()
    if not db_bom_item:
        raise HTTPException(status_code=404, detail="BOM item not found")

    update_data = bom_item_update.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_bom_item, field, value)

    db.commit()
    db.refresh(db_bom_item)
    return db_bom_item


@router.delete("/{bom_item_id}", status_code=204)
def delete_bom_item(bom_item_id: int, db: Session = Depends(get_db)):
    db_bom_item = db.query(BOMItem).filter(BOMItem.id == bom_item_id).first()
    if not db_bom_item:
        raise HTTPException(status_code=404, detail="BOM item not found")

    db.delete(db_bom_item)
    db.commit()
    return None
