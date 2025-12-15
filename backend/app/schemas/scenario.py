from pydantic import BaseModel, Field
from typing import Optional, Dict, Any
from datetime import datetime


class ScenarioBase(BaseModel):
    name: str = Field(..., max_length=200)
    description: Optional[str] = None
    product_id: int
    shift_schedule_id: Optional[int] = None
    demand_quantity: float = Field(..., gt=0)
    lot_size: float = Field(..., gt=0)


class ScenarioCreate(ScenarioBase):
    pass


class ScenarioUpdate(BaseModel):
    name: Optional[str] = Field(None, max_length=200)
    description: Optional[str] = None
    shift_schedule_id: Optional[int] = None
    demand_quantity: Optional[float] = Field(None, gt=0)
    lot_size: Optional[float] = Field(None, gt=0)


class ScenarioResults(BaseModel):
    material_cost: float
    labor_cost: float
    overhead_cost: float
    total_unit_cost: float
    total_lot_cost: float
    total_cycle_time_minutes: float
    total_setup_time_minutes: float
    total_production_time_minutes: float
    expected_good_units: float
    oee_availability: float
    oee_performance: float
    oee_quality: float
    oee_overall: float
    capacity_utilization: float
    throughput_per_week: float


class ScenarioResponse(ScenarioBase):
    id: int
    results: Optional[Dict[str, Any]] = None
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True
