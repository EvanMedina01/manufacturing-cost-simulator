# User Guide

## Introduction

The Manufacturing Cost & Operations Simulator is a web-based platform that enables you to model manufacturing processes, calculate production costs, and analyze operational KPIs through scenario-based simulations.

## Getting Started

### Step 1: Define Work Centers

Work centers represent the manufacturing resources where operations are performed.

1. Navigate to "Work Centers" from the top menu
2. Click "New Work Center"
3. Fill in the details:
   - Code: Unique identifier (e.g., WC-001)
   - Name: Descriptive name (e.g., Assembly Line 1)
   - Labor Rate: Cost per hour for labor
   - Overhead Rate: Overhead cost per hour
   - Availability Factor: Equipment uptime (0.0 to 1.0)

### Step 2: Define Operations

Operations are the specific manufacturing activities performed at work centers.

1. Navigate to "Operations"
2. Click "New Operation"
3. Fill in the details:
   - Code: Unique identifier (e.g., OP-CUT-001)
   - Name: Operation name (e.g., Material Cutting)
   - Work Center: Select the work center
   - Standard Time: Time per unit in minutes
   - Setup Time: One-time setup in minutes
   - Scrap Rate: Expected defect rate (0.0 to 1.0)

### Step 3: Define Products

Products are the items you manufacture.

1. Navigate to "Products"
2. Click "New Product"
3. Fill in basic information:
   - Code: Product identifier (e.g., PROD-001)
   - Name: Product name
   - Unit of Measure: units, kg, etc.

### Step 4: Add Bill of Materials (BOM)

BOM defines the materials and components needed to produce one unit of your product.

1. From the Products page, select a product
2. Add BOM items with:
   - Component code and name
   - Quantity needed per unit
   - Unit cost
   - Unit of measure

### Step 5: Create Routing

Routing defines the sequence of operations to manufacture the product.

1. Link operations to your product
2. Assign sequence numbers (10, 20, 30, etc.)
3. Operations are executed in sequence order

### Step 6: Define Shift Schedules

Shift schedules define the available production time.

1. Navigate to "Shift Schedules"
2. Create schedules with:
   - Shifts per day (1, 2, or 3)
   - Hours per shift
   - Days per week
   - Break time per shift

### Step 7: Create Scenarios

Scenarios model specific production situations.

1. Navigate to "Scenarios"
2. Click "New Scenario"
3. Configure:
   - Select product
   - Select shift schedule
   - Enter demand quantity
   - Enter lot size

### Step 8: Run Simulations

1. From the Scenarios page, click "Simulate" on a scenario
2. The system calculates:
   - Material, labor, and overhead costs
   - Total unit and lot costs
   - Production times
   - OEE metrics
   - Capacity utilization
   - Throughput

### Step 9: Analyze Results

View detailed results including:

**Cost Breakdown:**
- Material cost per unit
- Labor cost per unit
- Overhead cost per unit
- Total unit cost
- Total lot cost

**Production Metrics:**
- Total cycle time
- Setup time
- Expected good units
- Production time

**OEE (Overall Equipment Effectiveness):**
- Availability: Equipment uptime
- Performance: Speed efficiency
- Quality: Good units ratio
- Overall OEE: Product of all three

**Capacity Analysis:**
- Capacity utilization percentage
- Throughput per week

### Step 10: Compare Scenarios

1. Create multiple scenarios with different parameters
2. Navigate to "Compare" from the Scenarios page
3. Select scenarios to compare
4. View side-by-side comparisons of:
   - Costs
   - OEE metrics
   - Capacity utilization
   - Throughput

## Understanding the Calculations

### Material Cost
Sum of (component quantity × component unit cost) for all BOM items

### Labor Cost
Sum of (operation time × work center labor rate) for all operations

### Overhead Cost
Sum of (operation time × work center overhead rate) for all operations

### OEE Calculation

**Availability** = Work center availability factor

**Performance** = Ideal cycle time / Actual cycle time

**Quality** = Good units / Total units produced

**Overall OEE** = Availability × Performance × Quality

### Capacity Utilization
(Required production time / Available time) × 100

### Throughput
(Available time × Availability × Quality) / Product cycle time

## Best Practices

### Accurate Standard Times
Ensure standard times are based on actual measurements or time studies.

### Realistic Scrap Rates
Use historical scrap data for accurate quality metrics.

### Appropriate Lot Sizes
Balance setup costs with inventory holding costs.

### Regular Updates
Update costs, times, and rates as conditions change.

### Multiple Scenarios
Create scenarios for different demand levels, shift patterns, and configurations.

## Tips for Analysis

### What-If Analysis
- Create scenarios with different shift schedules
- Vary demand quantities to understand capacity limits
- Adjust lot sizes to optimize setup vs. inventory

### Cost Reduction
- Identify high-cost operations
- Compare material alternatives
- Optimize routing sequences

### Capacity Planning
- Determine maximum throughput
- Identify bottleneck operations
- Plan capacity expansions

### Quality Improvement
- Track scrap rates by operation
- Calculate quality impact on costs
- Set improvement targets

## Troubleshooting

### High Unit Costs
- Review BOM component costs
- Check labor and overhead rates
- Analyze operation times
- Consider process improvements

### Low OEE
- Improve equipment availability
- Reduce cycle times
- Decrease scrap rates
- Optimize setup procedures

### High Capacity Utilization
- Add shifts
- Improve OEE
- Reduce demand
- Add production capacity

### Negative Margins
- Reduce material costs
- Improve operational efficiency
- Adjust pricing
- Optimize product design

## Support

For technical issues or questions:
- Check the SETUP.md for installation help
- Review API_DOCUMENTATION.md for API details
- Check the interactive API docs at /docs
