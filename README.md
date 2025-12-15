# Manufacturing Cost & Operations Simulator

A modular web-based platform for modeling manufacturing processes, calculating production costs, and analyzing operational KPIs through scenario-based simulations.

## Overview

This system enables manufacturing engineers and analysts to:

- Define manufacturing processes (BOMs, operations, work centers)
- Calculate production costs and capacity
- Analyze KPIs such as OEE and throughput
- Run what-if scenarios to compare operational decisions
- Visualize results through interactive dashboards

## Technology Stack

### Backend
- FastAPI (Python web framework)
- SQLAlchemy (ORM)
- Pydantic (Data validation)
- PostgreSQL (Database)

### Frontend
- React with TypeScript
- Tailwind CSS
- Recharts (Data visualization)

### Infrastructure
- Docker & Docker Compose
- Local-first deployment

## Project Structure

```
manufacturing-cost-simulator/
├── backend/
│   ├── app/
│   │   ├── api/           # API endpoints
│   │   ├── core/          # Core configuration
│   │   ├── models/        # Database models
│   │   ├── schemas/       # Pydantic schemas
│   │   ├── services/      # Business logic
│   │   └── utils/         # Utilities
│   └── tests/             # Backend tests
├── frontend/
│   ├── src/
│   │   ├── components/    # React components
│   │   ├── pages/         # Page components
│   │   ├── services/      # API services
│   │   ├── types/         # TypeScript types
│   │   └── utils/         # Utilities
│   └── public/            # Static assets
└── docker-compose.yml     # Container orchestration
```

## Getting Started

### Prerequisites

- Docker and Docker Compose
- Node.js 18+ (for local frontend development)
- Python 3.11+ (for local backend development)

### Quick Start with Docker

1. Clone the repository
2. Navigate to the project directory
3. Start the application:

```bash
docker-compose up -d
```

4. Access the application:
   - Frontend: http://localhost:3000
   - Backend API: http://localhost:8000
   - API Documentation: http://localhost:8000/docs

### Local Development

#### Backend

```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

#### Frontend

```bash
cd frontend
npm install
npm run dev
```

## Features

### Manufacturing Modeling
- Product definition
- Bill of Materials (BOM) management
- Routing and operations sequencing
- Work center configuration
- Standard time and scrap rate definition

### Costing Engine
- Material cost calculation
- Labor cost per operation
- Overhead allocation
- Total unit cost analysis
- Production lot costing

### Capacity & Performance
- Shift schedule management
- Available production time calculation
- Machine availability tracking
- Capacity utilization analysis
- Throughput calculation
- Lead time estimation

### KPI Calculation
- OEE (Overall Equipment Effectiveness)
  - Availability
  - Performance
  - Quality
- Cost variance analysis
- Capacity utilization metrics

### Scenario Analysis
- Multiple scenario creation per product
- Variable modification (demand, times, scrap, shifts)
- Side-by-side comparison
- Impact analysis

### Reporting & Visualization
- Interactive dashboards
- KPI indicators
- Data tables and charts
- CSV export functionality

## API Documentation

The API documentation is automatically generated and available at `/docs` when the backend is running.

## Sample Data

The system includes sample data demonstrating:
- Complete manufacturing process modeling
- Cost calculation scenarios
- KPI computation examples
- Multi-scenario comparisons

## User Guide

### Creating a Product

1. Navigate to Products section
2. Define product details (name, code, description)
3. Add BOM components with quantities
4. Define routing operations
5. Assign work centers and standard times

### Running a Scenario

1. Select a product
2. Create a new scenario
3. Configure parameters (demand, shift schedule, etc.)
4. Run simulation
5. Analyze results in the dashboard

### Comparing Scenarios

1. Create multiple scenarios for the same product
2. Navigate to comparison view
3. Select scenarios to compare
4. Review cost, capacity, and KPI differences

## Contributing

This is a personal project. For questions or suggestions, please create an issue.

## License

MIT License
