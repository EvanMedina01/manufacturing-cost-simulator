from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from ..core.database import get_db
from ..models import ShiftSchedule
from ..schemas import ShiftScheduleCreate, ShiftScheduleUpdate, ShiftScheduleResponse

router = APIRouter(prefix="/shift-schedules", tags=["Shift Schedules"])


@router.post("/", response_model=ShiftScheduleResponse, status_code=201)
def create_shift_schedule(shift_schedule: ShiftScheduleCreate, db: Session = Depends(get_db)):
    db_shift_schedule = ShiftSchedule(**shift_schedule.model_dump())
    db.add(db_shift_schedule)
    db.commit()
    db.refresh(db_shift_schedule)
    return db_shift_schedule


@router.get("/", response_model=List[ShiftScheduleResponse])
def list_shift_schedules(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    shift_schedules = db.query(ShiftSchedule).offset(skip).limit(limit).all()
    return shift_schedules


@router.get("/{shift_schedule_id}", response_model=ShiftScheduleResponse)
def get_shift_schedule(shift_schedule_id: int, db: Session = Depends(get_db)):
    shift_schedule = db.query(ShiftSchedule).filter(ShiftSchedule.id == shift_schedule_id).first()
    if not shift_schedule:
        raise HTTPException(status_code=404, detail="Shift schedule not found")
    return shift_schedule


@router.put("/{shift_schedule_id}", response_model=ShiftScheduleResponse)
def update_shift_schedule(shift_schedule_id: int, shift_schedule_update: ShiftScheduleUpdate, db: Session = Depends(get_db)):
    db_shift_schedule = db.query(ShiftSchedule).filter(ShiftSchedule.id == shift_schedule_id).first()
    if not db_shift_schedule:
        raise HTTPException(status_code=404, detail="Shift schedule not found")

    update_data = shift_schedule_update.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_shift_schedule, field, value)

    db.commit()
    db.refresh(db_shift_schedule)
    return db_shift_schedule


@router.delete("/{shift_schedule_id}", status_code=204)
def delete_shift_schedule(shift_schedule_id: int, db: Session = Depends(get_db)):
    db_shift_schedule = db.query(ShiftSchedule).filter(ShiftSchedule.id == shift_schedule_id).first()
    if not db_shift_schedule:
        raise HTTPException(status_code=404, detail="Shift schedule not found")

    db.delete(db_shift_schedule)
    db.commit()
    return None
