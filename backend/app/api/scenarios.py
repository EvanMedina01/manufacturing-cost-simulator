from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from ..core.database import get_db
from ..models import Scenario, Product, ShiftSchedule
from ..schemas import ScenarioCreate, ScenarioUpdate, ScenarioResponse
from ..services import SimulationService

router = APIRouter(prefix="/scenarios", tags=["Scenarios"])


@router.post("/", response_model=ScenarioResponse, status_code=201)
def create_scenario(scenario: ScenarioCreate, db: Session = Depends(get_db)):
    product = db.query(Product).filter(Product.id == scenario.product_id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")

    if scenario.shift_schedule_id:
        shift_schedule = db.query(ShiftSchedule).filter(ShiftSchedule.id == scenario.shift_schedule_id).first()
        if not shift_schedule:
            raise HTTPException(status_code=404, detail="Shift schedule not found")

    db_scenario = Scenario(**scenario.model_dump())
    db.add(db_scenario)
    db.commit()
    db.refresh(db_scenario)
    return db_scenario


@router.get("/", response_model=List[ScenarioResponse])
def list_scenarios(product_id: int = None, skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    query = db.query(Scenario)
    if product_id:
        query = query.filter(Scenario.product_id == product_id)
    scenarios = query.offset(skip).limit(limit).all()
    return scenarios


@router.get("/{scenario_id}", response_model=ScenarioResponse)
def get_scenario(scenario_id: int, db: Session = Depends(get_db)):
    scenario = db.query(Scenario).filter(Scenario.id == scenario_id).first()
    if not scenario:
        raise HTTPException(status_code=404, detail="Scenario not found")
    return scenario


@router.put("/{scenario_id}", response_model=ScenarioResponse)
def update_scenario(scenario_id: int, scenario_update: ScenarioUpdate, db: Session = Depends(get_db)):
    db_scenario = db.query(Scenario).filter(Scenario.id == scenario_id).first()
    if not db_scenario:
        raise HTTPException(status_code=404, detail="Scenario not found")

    update_data = scenario_update.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_scenario, field, value)

    db.commit()
    db.refresh(db_scenario)
    return db_scenario


@router.delete("/{scenario_id}", status_code=204)
def delete_scenario(scenario_id: int, db: Session = Depends(get_db)):
    db_scenario = db.query(Scenario).filter(Scenario.id == scenario_id).first()
    if not db_scenario:
        raise HTTPException(status_code=404, detail="Scenario not found")

    db.delete(db_scenario)
    db.commit()
    return None


@router.post("/{scenario_id}/simulate", response_model=ScenarioResponse)
def simulate_scenario(scenario_id: int, db: Session = Depends(get_db)):
    scenario = db.query(Scenario).filter(Scenario.id == scenario_id).first()
    if not scenario:
        raise HTTPException(status_code=404, detail="Scenario not found")

    results = SimulationService.run_scenario_simulation(db, scenario)

    scenario.results = results
    db.commit()
    db.refresh(scenario)

    return scenario
