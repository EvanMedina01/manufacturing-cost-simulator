from sqlalchemy.orm import Session
from ..models import Product, BOMItem, WorkCenter, Operation, Routing, ShiftSchedule, Scenario
from ..core.database import SessionLocal


def seed_sample_data():
    db = SessionLocal()

    try:
        print("Seeding sample data...")

        work_center_1 = WorkCenter(
            code="WC-CUT",
            name="Cutting Station",
            description="Automated cutting and trimming",
            labor_rate_per_hour=25.0,
            overhead_rate_per_hour=15.0,
            availability_factor=0.85
        )
        db.add(work_center_1)

        work_center_2 = WorkCenter(
            code="WC-ASM",
            name="Assembly Line",
            description="Manual assembly operations",
            labor_rate_per_hour=22.0,
            overhead_rate_per_hour=12.0,
            availability_factor=0.90
        )
        db.add(work_center_2)

        work_center_3 = WorkCenter(
            code="WC-PKG",
            name="Packaging Station",
            description="Final packaging and labeling",
            labor_rate_per_hour=18.0,
            overhead_rate_per_hour=8.0,
            availability_factor=0.92
        )
        db.add(work_center_3)

        db.flush()

        operation_1 = Operation(
            code="OP-CUT-001",
            name="Material Cutting",
            description="Cut raw materials to size",
            work_center_id=work_center_1.id,
            standard_time_minutes=5.0,
            setup_time_minutes=15.0,
            scrap_rate=0.03
        )
        db.add(operation_1)

        operation_2 = Operation(
            code="OP-ASM-001",
            name="Component Assembly",
            description="Assemble main components",
            work_center_id=work_center_2.id,
            standard_time_minutes=12.0,
            setup_time_minutes=10.0,
            scrap_rate=0.02
        )
        db.add(operation_2)

        operation_3 = Operation(
            code="OP-ASM-002",
            name="Final Assembly",
            description="Complete product assembly",
            work_center_id=work_center_2.id,
            standard_time_minutes=8.0,
            setup_time_minutes=5.0,
            scrap_rate=0.015
        )
        db.add(operation_3)

        operation_4 = Operation(
            code="OP-PKG-001",
            name="Product Packaging",
            description="Pack and label finished products",
            work_center_id=work_center_3.id,
            standard_time_minutes=3.0,
            setup_time_minutes=5.0,
            scrap_rate=0.01
        )
        db.add(operation_4)

        db.flush()

        product_1 = Product(
            code="PROD-001",
            name="Widget Alpha",
            description="Standard widget product line",
            unit_of_measure="units"
        )
        db.add(product_1)

        product_2 = Product(
            code="PROD-002",
            name="Widget Beta",
            description="Premium widget with advanced features",
            unit_of_measure="units"
        )
        db.add(product_2)

        db.flush()

        bom_items_1 = [
            BOMItem(
                product_id=product_1.id,
                component_code="MAT-001",
                component_name="Steel Sheet",
                quantity=2.5,
                unit_of_measure="kg",
                unit_cost=8.50,
                notes="Raw material for cutting"
            ),
            BOMItem(
                product_id=product_1.id,
                component_code="COMP-001",
                component_name="Fasteners Kit",
                quantity=1.0,
                unit_of_measure="kit",
                unit_cost=3.20
            ),
            BOMItem(
                product_id=product_1.id,
                component_code="PKG-001",
                component_name="Product Box",
                quantity=1.0,
                unit_of_measure="unit",
                unit_cost=1.50
            ),
        ]
        db.add_all(bom_items_1)

        bom_items_2 = [
            BOMItem(
                product_id=product_2.id,
                component_code="MAT-002",
                component_name="Aluminum Sheet",
                quantity=3.0,
                unit_of_measure="kg",
                unit_cost=12.00
            ),
            BOMItem(
                product_id=product_2.id,
                component_code="COMP-002",
                component_name="Premium Fasteners",
                quantity=1.0,
                unit_of_measure="kit",
                unit_cost=5.50
            ),
            BOMItem(
                product_id=product_2.id,
                component_code="COMP-003",
                component_name="Electronic Module",
                quantity=1.0,
                unit_of_measure="unit",
                unit_cost=15.00
            ),
            BOMItem(
                product_id=product_2.id,
                component_code="PKG-002",
                component_name="Premium Box",
                quantity=1.0,
                unit_of_measure="unit",
                unit_cost=3.00
            ),
        ]
        db.add_all(bom_items_2)

        db.flush()

        routings_1 = [
            Routing(product_id=product_1.id, operation_id=operation_1.id, sequence=10),
            Routing(product_id=product_1.id, operation_id=operation_2.id, sequence=20),
            Routing(product_id=product_1.id, operation_id=operation_3.id, sequence=30),
            Routing(product_id=product_1.id, operation_id=operation_4.id, sequence=40),
        ]
        db.add_all(routings_1)

        routings_2 = [
            Routing(product_id=product_2.id, operation_id=operation_1.id, sequence=10),
            Routing(product_id=product_2.id, operation_id=operation_2.id, sequence=20),
            Routing(product_id=product_2.id, operation_id=operation_3.id, sequence=30),
            Routing(product_id=product_2.id, operation_id=operation_4.id, sequence=40),
        ]
        db.add_all(routings_2)

        db.flush()

        shift_1 = ShiftSchedule(
            name="Standard Single Shift",
            description="8 hours, 5 days per week",
            shifts_per_day=1,
            hours_per_shift=8.0,
            days_per_week=5,
            breaks_minutes_per_shift=30.0
        )
        db.add(shift_1)

        shift_2 = ShiftSchedule(
            name="Two Shift Operation",
            description="16 hours, 5 days per week",
            shifts_per_day=2,
            hours_per_shift=8.0,
            days_per_week=5,
            breaks_minutes_per_shift=30.0
        )
        db.add(shift_2)

        shift_3 = ShiftSchedule(
            name="24/7 Continuous",
            description="Three shifts, seven days",
            shifts_per_day=3,
            hours_per_shift=8.0,
            days_per_week=7,
            breaks_minutes_per_shift=30.0
        )
        db.add(shift_3)

        db.flush()

        scenario_1 = Scenario(
            product_id=product_1.id,
            shift_schedule_id=shift_1.id,
            name="Widget Alpha - Base Production",
            description="Standard production scenario with single shift",
            demand_quantity=1000.0,
            lot_size=100.0
        )
        db.add(scenario_1)

        scenario_2 = Scenario(
            product_id=product_1.id,
            shift_schedule_id=shift_2.id,
            name="Widget Alpha - High Volume",
            description="Increased production with two shifts",
            demand_quantity=2000.0,
            lot_size=200.0
        )
        db.add(scenario_2)

        scenario_3 = Scenario(
            product_id=product_2.id,
            shift_schedule_id=shift_1.id,
            name="Widget Beta - Standard Run",
            description="Premium product standard production",
            demand_quantity=500.0,
            lot_size=50.0
        )
        db.add(scenario_3)

        db.commit()
        print("Sample data seeded successfully!")

    except Exception as e:
        print(f"Error seeding data: {e}")
        db.rollback()
    finally:
        db.close()


if __name__ == "__main__":
    seed_sample_data()
