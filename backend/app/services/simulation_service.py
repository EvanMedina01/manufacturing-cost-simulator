from sqlalchemy.orm import Session
from ..models import Scenario, Product, ShiftSchedule, Routing, Operation, WorkCenter
from .costing_service import CostingService
from .capacity_service import CapacityService
from typing import Dict


class SimulationService:

    @staticmethod
    def run_scenario_simulation(db: Session, scenario: Scenario) -> Dict:
        costing_results = CostingService.calculate_product_cost(
            db=db,
            product_id=scenario.product_id,
            quantity=scenario.demand_quantity,
            lot_size=scenario.lot_size
        )

        total_cycle_time_hours = costing_results["total_cycle_time_minutes"] / 60.0
        total_setup_time_hours = costing_results["total_setup_time_minutes"] / 60.0
        total_production_time_hours = total_cycle_time_hours + total_setup_time_hours

        routings = (
            db.query(Routing)
            .filter(Routing.product_id == scenario.product_id)
            .order_by(Routing.sequence)
            .all()
        )

        expected_good_units = scenario.demand_quantity
        for routing in routings:
            operation = routing.operation
            scrap_rate = operation.scrap_rate
            expected_good_units *= (1 - scrap_rate)

        total_quality_rate = expected_good_units / scenario.demand_quantity if scenario.demand_quantity > 0 else 1.0

        if scenario.shift_schedule_id:
            shift_schedule = db.query(ShiftSchedule).filter(
                ShiftSchedule.id == scenario.shift_schedule_id
            ).first()

            if shift_schedule:
                available_hours_per_week = CapacityService.calculate_available_time_per_week(shift_schedule)

                first_routing = routings[0] if routings else None
                availability_factor = 0.85

                if first_routing:
                    work_center = first_routing.operation.work_center
                    availability_factor = work_center.availability_factor

                throughput_per_week = CapacityService.calculate_throughput(
                    product_cycle_time_hours=total_cycle_time_hours / scenario.demand_quantity,
                    available_hours_per_week=available_hours_per_week,
                    availability_factor=availability_factor,
                    quality_rate=total_quality_rate
                )

                capacity_utilization = CapacityService.calculate_capacity_utilization(
                    required_time_hours=total_production_time_hours,
                    available_time_hours=available_hours_per_week
                )

                actual_cycle_time = total_production_time_hours / scenario.demand_quantity if scenario.demand_quantity > 0 else 0
                ideal_cycle_time = total_cycle_time_hours / scenario.demand_quantity if scenario.demand_quantity > 0 else 0

                oee = CapacityService.calculate_oee(
                    availability_factor=availability_factor,
                    actual_cycle_time=actual_cycle_time,
                    ideal_cycle_time=ideal_cycle_time,
                    good_units=expected_good_units,
                    total_units=scenario.demand_quantity
                )
            else:
                throughput_per_week = 0.0
                capacity_utilization = 0.0
                oee = {
                    "availability": 0.0,
                    "performance": 0.0,
                    "quality": total_quality_rate,
                    "overall": 0.0,
                }
        else:
            throughput_per_week = 0.0
            capacity_utilization = 0.0
            oee = {
                "availability": 0.0,
                "performance": 0.0,
                "quality": total_quality_rate,
                "overall": 0.0,
            }

        results = {
            "material_cost": costing_results["material_cost"],
            "labor_cost": costing_results["labor_cost"],
            "overhead_cost": costing_results["overhead_cost"],
            "total_unit_cost": costing_results["total_unit_cost"],
            "total_lot_cost": costing_results["total_lot_cost"],
            "total_cycle_time_minutes": costing_results["total_cycle_time_minutes"],
            "total_setup_time_minutes": costing_results["total_setup_time_minutes"],
            "total_production_time_minutes": total_production_time_hours * 60,
            "expected_good_units": expected_good_units,
            "oee_availability": oee["availability"],
            "oee_performance": oee["performance"],
            "oee_quality": oee["quality"],
            "oee_overall": oee["overall"],
            "capacity_utilization": capacity_utilization,
            "throughput_per_week": throughput_per_week,
            "operations_details": costing_results["operations_details"],
        }

        return results
