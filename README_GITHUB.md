# Manufacturing Cost & Operations Simulator

> A modern web-based platform for manufacturing process modeling, cost analysis, and operational performance simulation.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python](https://img.shields.io/badge/python-3.11-blue.svg)](https://www.python.org/downloads/)
[![React](https://img.shields.io/badge/react-18.2-61dafb.svg)](https://reactjs.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.109-009688.svg)](https://fastapi.tiangolo.com/)

## Overview

This system enables manufacturing engineers and operations analysts to model production processes, calculate detailed costs, and analyze performance metrics through scenario-based simulations. It eliminates error-prone spreadsheets by providing a centralized, validated, and visual platform for manufacturing analysis.

## Key Features

- **Manufacturing Modeling**: Products, BOMs, Work Centers, Operations, and Routings
- **Cost Calculation**: Automated calculation of material, labor, and overhead costs
- **Capacity Analysis**: Throughput, utilization, and bottleneck identification
- **OEE Metrics**: Overall Equipment Effectiveness (Availability × Performance × Quality)
- **Scenario Comparison**: Side-by-side analysis of production alternatives
- **Interactive Dashboards**: Real-time visualization with charts and KPIs

## Screenshots

### Modern UI Design
- Innovative layout without traditional fixed sidebars
- Glassmorphism effects and vibrant gradients
- Responsive card-based interface
- Interactive data visualizations

## Tech Stack

### Backend
- **FastAPI** - Modern Python web framework
- **SQLAlchemy** - ORM for database management
- **Pydantic** - Data validation
- **PostgreSQL** - Relational database

### Frontend
- **React 18** - UI library with TypeScript
- **Tailwind CSS** - Utility-first styling
- **Recharts** - Data visualization
- **Framer Motion** - Smooth animations
- **Vite** - Build tool and dev server

### Infrastructure
- **Docker** - Containerization
- **Docker Compose** - Multi-container orchestration

## Quick Start

### Prerequisites
- Docker Desktop installed
- Docker Compose v2.0+

### Installation

1. Clone the repository:
```bash
git clone <your-repo-url>
cd manufacturing-cost-simulator
```

2. Start the application:
```bash
./start.sh
```

Or manually:
```bash
docker-compose up -d
docker-compose exec backend python -m app.utils.seed_data
```

3. Access the application:
- Frontend: http://localhost:3000
- API Docs: http://localhost:8000/docs

## Documentation

- [Setup Guide](SETUP.md) - Detailed installation and configuration
- [API Documentation](API_DOCUMENTATION.md) - Complete API reference
- [User Guide](USER_GUIDE.md) - Step-by-step usage instructions
- [Security Policy](SECURITY.md) - Security considerations and best practices

## Project Structure

```
manufacturing-cost-simulator/
├── backend/                 # FastAPI application
│   ├── app/
│   │   ├── api/            # REST API endpoints
│   │   ├── core/           # Configuration
│   │   ├── models/         # Database models
│   │   ├── schemas/        # Pydantic schemas
│   │   ├── services/       # Business logic
│   │   └── utils/          # Utilities & seed data
│   └── requirements.txt
├── frontend/               # React application
│   ├── src/
│   │   ├── components/     # Reusable components
│   │   ├── pages/          # Page components
│   │   ├── services/       # API client
│   │   └── types/          # TypeScript types
│   └── package.json
└── docker-compose.yml      # Container orchestration
```

## Use Cases

### For Industrial Engineers
- Model complete manufacturing processes
- Calculate standard costs
- Analyze production capacity
- Optimize operation sequences

### For Operations Analysts
- Run what-if scenario simulations
- Compare production alternatives
- Identify bottlenecks
- Evaluate operational changes

### For Manufacturing Managers
- Visualize real-time KPIs
- Make data-driven decisions
- Plan future capacity
- Justify equipment investments

## Core Calculations

- **Material Cost**: Sum of (component quantity × unit cost)
- **Labor Cost**: Sum of (operation time × labor rate)
- **Overhead Cost**: Sum of (operation time × overhead rate)
- **OEE**: Availability × Performance × Quality
- **Throughput**: (Available time × OEE) / Cycle time
- **Utilization**: (Required time / Available time) × 100

## Security Note

This project is designed for local development and demonstration. Before deploying to production:

1. Generate a strong SECRET_KEY
2. Implement authentication/authorization
3. Use HTTPS
4. Secure database credentials
5. Review [SECURITY.md](SECURITY.md) for complete guidelines

**Do NOT use default credentials in production.**

## Sample Data

The system includes realistic sample data:
- 3 work centers (Cutting, Assembly, Packaging)
- 4 operations with standard times
- 2 products with complete BOMs
- 3 shift schedules
- 3 simulation scenarios

## Development

### Local Backend Development
```bash
cd backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

### Local Frontend Development
```bash
cd frontend
npm install
npm run dev
```

## Testing

The project includes sample data for testing all features:
- Create products and BOMs
- Configure work centers and operations
- Define routing sequences
- Run production simulations
- Compare multiple scenarios

## Roadmap

Future enhancements could include:
- User authentication and authorization
- Advanced production scheduling
- PDF report generation
- Multi-currency support
- Real-time collaboration
- Mobile application
- ERP system integration

## Contributing

This is a personal project created for portfolio demonstration. If you find bugs or have suggestions, please open an issue.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Author

Created as a professional full-stack development project demonstrating:
- Industrial engineering domain knowledge
- Modern web application architecture
- Full-stack development capabilities
- Docker containerization
- Professional documentation practices

## Acknowledgments

- Built with modern open-source technologies
- Follows software engineering best practices
- Implements real-world manufacturing calculations
- Designed for usability and maintainability

---

**Note**: This is a demonstration/portfolio project. For production use, implement proper security measures, authentication, and follow the guidelines in SECURITY.md.
