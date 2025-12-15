# API Documentation

Base URL: `http://localhost:8000/api/v1`

## Authentication

Currently, the API does not require authentication. This can be added in future versions.

## Endpoints Overview

### Products
- `GET /products` - List all products
- `GET /products/{id}` - Get product by ID
- `POST /products` - Create new product
- `PUT /products/{id}` - Update product
- `DELETE /products/{id}` - Delete product

### BOM Items
- `GET /bom-items?product_id={id}` - List BOM items (optionally filter by product)
- `GET /bom-items/{id}` - Get BOM item by ID
- `POST /bom-items` - Create new BOM item
- `PUT /bom-items/{id}` - Update BOM item
- `DELETE /bom-items/{id}` - Delete BOM item

### Work Centers
- `GET /work-centers` - List all work centers
- `GET /work-centers/{id}` - Get work center by ID
- `POST /work-centers` - Create new work center
- `PUT /work-centers/{id}` - Update work center
- `DELETE /work-centers/{id}` - Delete work center

### Operations
- `GET /operations` - List all operations
- `GET /operations/{id}` - Get operation by ID
- `POST /operations` - Create new operation
- `PUT /operations/{id}` - Update operation
- `DELETE /operations/{id}` - Delete operation

### Routings
- `GET /routings?product_id={id}` - List routings (optionally filter by product)
- `GET /routings/{id}` - Get routing by ID
- `POST /routings` - Create new routing
- `PUT /routings/{id}` - Update routing
- `DELETE /routings/{id}` - Delete routing

### Shift Schedules
- `GET /shift-schedules` - List all shift schedules
- `GET /shift-schedules/{id}` - Get shift schedule by ID
- `POST /shift-schedules` - Create new shift schedule
- `PUT /shift-schedules/{id}` - Update shift schedule
- `DELETE /shift-schedules/{id}` - Delete shift schedule

### Scenarios
- `GET /scenarios?product_id={id}` - List scenarios (optionally filter by product)
- `GET /scenarios/{id}` - Get scenario by ID
- `POST /scenarios` - Create new scenario
- `PUT /scenarios/{id}` - Update scenario
- `DELETE /scenarios/{id}` - Delete scenario
- `POST /scenarios/{id}/simulate` - Run simulation for scenario

## Example Requests

### Create a Product

```bash
curl -X POST http://localhost:8000/api/v1/products \
  -H "Content-Type: application/json" \
  -d '{
    "code": "PROD-001",
    "name": "Widget Alpha",
    "description": "Standard widget product",
    "unit_of_measure": "units"
  }'
```

### Create a BOM Item

```bash
curl -X POST http://localhost:8000/api/v1/bom-items \
  -H "Content-Type: application/json" \
  -d '{
    "product_id": 1,
    "component_code": "MAT-001",
    "component_name": "Steel Sheet",
    "quantity": 2.5,
    "unit_of_measure": "kg",
    "unit_cost": 8.50,
    "notes": "Raw material"
  }'
```

### Create a Work Center

```bash
curl -X POST http://localhost:8000/api/v1/work-centers \
  -H "Content-Type: application/json" \
  -d '{
    "code": "WC-001",
    "name": "Assembly Line 1",
    "description": "Main assembly operations",
    "labor_rate_per_hour": 25.0,
    "overhead_rate_per_hour": 15.0,
    "availability_factor": 0.85
  }'
```

### Create an Operation

```bash
curl -X POST http://localhost:8000/api/v1/operations \
  -H "Content-Type: application/json" \
  -d '{
    "code": "OP-001",
    "name": "Assembly",
    "description": "Main assembly operation",
    "work_center_id": 1,
    "standard_time_minutes": 10.0,
    "setup_time_minutes": 5.0,
    "scrap_rate": 0.02
  }'
```

### Create a Routing

```bash
curl -X POST http://localhost:8000/api/v1/routings \
  -H "Content-Type: application/json" \
  -d '{
    "product_id": 1,
    "operation_id": 1,
    "sequence": 10
  }'
```

### Create a Shift Schedule

```bash
curl -X POST http://localhost:8000/api/v1/shift-schedules \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Standard Shift",
    "description": "8 hours, 5 days per week",
    "shifts_per_day": 1,
    "hours_per_shift": 8.0,
    "days_per_week": 5,
    "breaks_minutes_per_shift": 30.0
  }'
```

### Create and Simulate a Scenario

Create scenario:

```bash
curl -X POST http://localhost:8000/api/v1/scenarios \
  -H "Content-Type: application/json" \
  -d '{
    "product_id": 1,
    "shift_schedule_id": 1,
    "name": "Base Production",
    "description": "Standard production scenario",
    "demand_quantity": 1000.0,
    "lot_size": 100.0
  }'
```

Run simulation:

```bash
curl -X POST http://localhost:8000/api/v1/scenarios/1/simulate
```

## Response Format

All successful responses return JSON data. Error responses include a detail message.

### Success Response Example

```json
{
  "id": 1,
  "code": "PROD-001",
  "name": "Widget Alpha",
  "description": "Standard widget product",
  "unit_of_measure": "units",
  "created_at": "2024-01-15T10:30:00Z",
  "updated_at": null
}
```

### Error Response Example

```json
{
  "detail": "Product not found"
}
```

## Scenario Simulation Results

When you simulate a scenario, the results are stored in the `results` field:

```json
{
  "id": 1,
  "name": "Base Production",
  "product_id": 1,
  "demand_quantity": 1000,
  "lot_size": 100,
  "results": {
    "material_cost": 24.20,
    "labor_cost": 12.50,
    "overhead_cost": 8.30,
    "total_unit_cost": 45.00,
    "total_lot_cost": 45000.00,
    "total_cycle_time_minutes": 280.0,
    "total_setup_time_minutes": 35.0,
    "total_production_time_minutes": 315.0,
    "expected_good_units": 940.0,
    "oee_availability": 0.85,
    "oee_performance": 0.95,
    "oee_quality": 0.94,
    "oee_overall": 0.76,
    "capacity_utilization": 65.5,
    "throughput_per_week": 850.0
  }
}
```

## Interactive Documentation

For interactive API testing, visit:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc
