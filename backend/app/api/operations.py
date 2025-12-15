from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from ..core.database import get_db
from ..models import Operation, WorkCenter
from ..schemas import OperationCreate, OperationUpdate, OperationResponse

router = APIRouter(prefix="/operations", tags=["Operations"])


@router.post("/", response_model=OperationResponse, status_code=201)
def create_operation(operation: OperationCreate, db: Session = Depends(get_db)):
    existing = db.query(Operation).filter(Operation.code == operation.code).first()
    if existing:
        raise HTTPException(status_code=400, detail="Operation code already exists")

    work_center = db.query(WorkCenter).filter(WorkCenter.id == operation.work_center_id).first()
    if not work_center:
        raise HTTPException(status_code=404, detail="Work center not found")

    db_operation = Operation(**operation.model_dump())
    db.add(db_operation)
    db.commit()
    db.refresh(db_operation)
    return db_operation


@router.get("/", response_model=List[OperationResponse])
def list_operations(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    operations = db.query(Operation).offset(skip).limit(limit).all()
    return operations


@router.get("/{operation_id}", response_model=OperationResponse)
def get_operation(operation_id: int, db: Session = Depends(get_db)):
    operation = db.query(Operation).filter(Operation.id == operation_id).first()
    if not operation:
        raise HTTPException(status_code=404, detail="Operation not found")
    return operation


@router.put("/{operation_id}", response_model=OperationResponse)
def update_operation(operation_id: int, operation_update: OperationUpdate, db: Session = Depends(get_db)):
    db_operation = db.query(Operation).filter(Operation.id == operation_id).first()
    if not db_operation:
        raise HTTPException(status_code=404, detail="Operation not found")

    update_data = operation_update.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_operation, field, value)

    db.commit()
    db.refresh(db_operation)
    return db_operation


@router.delete("/{operation_id}", status_code=204)
def delete_operation(operation_id: int, db: Session = Depends(get_db)):
    db_operation = db.query(Operation).filter(Operation.id == operation_id).first()
    if not db_operation:
        raise HTTPException(status_code=404, detail="Operation not found")

    db.delete(db_operation)
    db.commit()
    return None
