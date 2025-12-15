from typing import Dict
from sqlalchemy.orm import Session
from ..models import ShiftSchedule, WorkCenter, Operation, Routing


class CapacityService:

    @staticmethod
    def calculate_available_time_per_week(shift_schedule: ShiftSchedule) -> float:
        hours_per_shift = shift_schedule.hours_per_shift
        breaks_hours = shift_schedule.breaks_minutes_per_shift / 60.0
        net_hours_per_shift = hours_per_shift - breaks_hours

        shifts_per_week = shift_schedule.shifts_per_day * shift_schedule.days_per_week

        available_hours_per_week = net_hours_per_shift * shifts_per_week

        return available_hours_per_week

    @staticmethod
    def calculate_oee(
        availability_factor: float,
        actual_cycle_time: float,
        ideal_cycle_time: float,
        good_units: float,
        total_units: float
    ) -> Dict[str, float]:
        availability = availability_factor

        performance = ideal_cycle_time / actual_cycle_time if actual_cycle_time > 0 else 0.0
        performance = min(performance, 1.0)

        quality = good_units / total_units if total_units > 0 else 0.0

        oee = availability * performance * quality

        return {
            "availability": availability,
            "performance": performance,
            "quality": quality,
            "overall": oee,
        }

    @staticmethod
    def calculate_throughput(
        product_cycle_time_hours: float,
        available_hours_per_week: float,
        availability_factor: float,
        quality_rate: float
    ) -> float:
        effective_hours = available_hours_per_week * availability_factor

        if product_cycle_time_hours <= 0:
            return 0.0

        theoretical_units = effective_hours / product_cycle_time_hours

        good_units = theoretical_units * quality_rate

        return good_units

    @staticmethod
    def calculate_capacity_utilization(
        required_time_hours: float,
        available_time_hours: float
    ) -> float:
        if available_time_hours <= 0:
            return 0.0

        utilization = (required_time_hours / available_time_hours) * 100.0

        return utilization

    @staticmethod
    def calculate_product_capacity_requirements(
        db: Session,
        product_id: int,
        demand_quantity: float,
        lot_size: float
    ) -> Dict:
        routings = (
            db.query(Routing)
            .filter(Routing.product_id == product_id)
            .order_by(Routing.sequence)
            .all()
        )

        total_cycle_time_hours = 0.0
        total_setup_time_hours = 0.0
        bottleneck_operation = None
        max_cycle_time = 0.0

        for routing in routings:
            operation = routing.operation

            scrap_factor = 1 / (1 - operation.scrap_rate) if operation.scrap_rate < 1 else 1.0
            adjusted_quantity = demand_quantity * scrap_factor

            cycle_time_hours = (operation.standard_time_minutes / 60.0) * adjusted_quantity
            setup_time_hours = operation.setup_time_minutes / 60.0

            total_cycle_time_hours += cycle_time_hours
            total_setup_time_hours += setup_time_hours

            if cycle_time_hours > max_cycle_time:
                max_cycle_time = cycle_time_hours
                bottleneck_operation = {
                    "operation_code": operation.code,
                    "operation_name": operation.name,
                    "cycle_time_hours": cycle_time_hours,
                }

        total_time_hours = total_cycle_time_hours + total_setup_time_hours

        return {
            "product_id": product_id,
            "demand_quantity": demand_quantity,
            "lot_size": lot_size,
            "total_cycle_time_hours": total_cycle_time_hours,
            "total_setup_time_hours": total_setup_time_hours,
            "total_time_hours": total_time_hours,
            "bottleneck_operation": bottleneck_operation,
        }
