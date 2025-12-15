from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from ..core.database import get_db
from ..models import WorkCenter
from ..schemas import WorkCenterCreate, WorkCenterUpdate, WorkCenterResponse

router = APIRouter(prefix="/work-centers", tags=["Work Centers"])


@router.post("/", response_model=WorkCenterResponse, status_code=201)
def create_work_center(work_center: WorkCenterCreate, db: Session = Depends(get_db)):
    existing = db.query(WorkCenter).filter(WorkCenter.code == work_center.code).first()
    if existing:
        raise HTTPException(status_code=400, detail="Work center code already exists")

    db_work_center = WorkCenter(**work_center.model_dump())
    db.add(db_work_center)
    db.commit()
    db.refresh(db_work_center)
    return db_work_center


@router.get("/", response_model=List[WorkCenterResponse])
def list_work_centers(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    work_centers = db.query(WorkCenter).offset(skip).limit(limit).all()
    return work_centers


@router.get("/{work_center_id}", response_model=WorkCenterResponse)
def get_work_center(work_center_id: int, db: Session = Depends(get_db)):
    work_center = db.query(WorkCenter).filter(WorkCenter.id == work_center_id).first()
    if not work_center:
        raise HTTPException(status_code=404, detail="Work center not found")
    return work_center


@router.put("/{work_center_id}", response_model=WorkCenterResponse)
def update_work_center(work_center_id: int, work_center_update: WorkCenterUpdate, db: Session = Depends(get_db)):
    db_work_center = db.query(WorkCenter).filter(WorkCenter.id == work_center_id).first()
    if not db_work_center:
        raise HTTPException(status_code=404, detail="Work center not found")

    update_data = work_center_update.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_work_center, field, value)

    db.commit()
    db.refresh(db_work_center)
    return db_work_center


@router.delete("/{work_center_id}", status_code=204)
def delete_work_center(work_center_id: int, db: Session = Depends(get_db)):
    db_work_center = db.query(WorkCenter).filter(WorkCenter.id == work_center_id).first()
    if not db_work_center:
        raise HTTPException(status_code=404, detail="Work center not found")

    db.delete(db_work_center)
    db.commit()
    return None
