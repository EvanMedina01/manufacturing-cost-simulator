from typing import List
from sqlalchemy.orm import Session
from ..models import Product, BOMItem, Operation, Routing, WorkCenter


class CostingService:

    @staticmethod
    def calculate_material_cost(db: Session, product_id: int) -> float:
        bom_items = db.query(BOMItem).filter(BOMItem.product_id == product_id).all()

        total_material_cost = sum(
            item.quantity * item.unit_cost for item in bom_items
        )

        return total_material_cost

    @staticmethod
    def calculate_operation_cost(
        operation: Operation,
        work_center: WorkCenter,
        quantity: float = 1.0,
        lot_size: float = 1.0
    ) -> dict:
        standard_time_hours = operation.standard_time_minutes / 60.0
        setup_time_hours = operation.setup_time_minutes / 60.0

        scrap_factor = 1 / (1 - operation.scrap_rate) if operation.scrap_rate < 1 else 1.0

        adjusted_quantity = quantity * scrap_factor

        cycle_time_per_unit = standard_time_hours
        total_cycle_time = cycle_time_per_unit * adjusted_quantity

        setup_time_per_unit = setup_time_hours / lot_size if lot_size > 0 else setup_time_hours

        total_operation_time = total_cycle_time + (setup_time_hours if lot_size > 0 else 0)

        labor_cost_per_unit = (cycle_time_per_unit + setup_time_per_unit) * work_center.labor_rate_per_hour
        overhead_cost_per_unit = (cycle_time_per_unit + setup_time_per_unit) * work_center.overhead_rate_per_hour

        return {
            "operation_id": operation.id,
            "operation_code": operation.code,
            "operation_name": operation.name,
            "work_center_code": work_center.code,
            "standard_time_minutes": operation.standard_time_minutes,
            "setup_time_minutes": operation.setup_time_minutes,
            "scrap_rate": operation.scrap_rate,
            "scrap_factor": scrap_factor,
            "adjusted_quantity": adjusted_quantity,
            "cycle_time_hours": total_cycle_time,
            "setup_time_hours": setup_time_hours,
            "total_operation_time_hours": total_operation_time,
            "labor_cost_per_unit": labor_cost_per_unit,
            "overhead_cost_per_unit": overhead_cost_per_unit,
            "total_cost_per_unit": labor_cost_per_unit + overhead_cost_per_unit,
        }

    @staticmethod
    def calculate_product_cost(
        db: Session,
        product_id: int,
        quantity: float = 1.0,
        lot_size: float = 1.0
    ) -> dict:
        material_cost = CostingService.calculate_material_cost(db, product_id)

        routings = (
            db.query(Routing)
            .filter(Routing.product_id == product_id)
            .order_by(Routing.sequence)
            .all()
        )

        operations_cost_details = []
        total_labor_cost = 0.0
        total_overhead_cost = 0.0
        total_cycle_time_minutes = 0.0
        total_setup_time_minutes = 0.0

        for routing in routings:
            operation = routing.operation
            work_center = operation.work_center

            op_cost = CostingService.calculate_operation_cost(
                operation, work_center, quantity, lot_size
            )

            operations_cost_details.append(op_cost)
            total_labor_cost += op_cost["labor_cost_per_unit"]
            total_overhead_cost += op_cost["overhead_cost_per_unit"]
            total_cycle_time_minutes += op_cost["cycle_time_hours"] * 60
            total_setup_time_minutes += op_cost["setup_time_hours"] * 60

        total_unit_cost = material_cost + total_labor_cost + total_overhead_cost
        total_lot_cost = total_unit_cost * quantity

        return {
            "product_id": product_id,
            "quantity": quantity,
            "lot_size": lot_size,
            "material_cost": material_cost,
            "labor_cost": total_labor_cost,
            "overhead_cost": total_overhead_cost,
            "total_unit_cost": total_unit_cost,
            "total_lot_cost": total_lot_cost,
            "total_cycle_time_minutes": total_cycle_time_minutes,
            "total_setup_time_minutes": total_setup_time_minutes,
            "operations_details": operations_cost_details,
        }
