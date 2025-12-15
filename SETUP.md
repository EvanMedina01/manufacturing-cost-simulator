# Setup Guide

## Prerequisites

Before starting, ensure you have the following installed:

- Docker Desktop (version 20.10 or higher)
- Docker Compose (version 2.0 or higher)
- Git (for version control)

Optional for local development:
- Node.js 18+ and npm
- Python 3.11+

## Quick Start with Docker

### 1. Clone or Navigate to Project Directory

```bash
cd manufacturing-cost-simulator
```

### 2. Create Backend Environment File

```bash
cd backend
cp .env.example .env
```

Edit the `.env` file if you want to customize settings.

### 3. Start the Application

From the project root directory:

```bash
docker-compose up -d
```

This will start three containers:
- PostgreSQL database on port 5432
- FastAPI backend on port 8000
- React frontend on port 3000

### 4. Wait for Services to Start

The first time you run this, Docker will build the images. This may take a few minutes.

Check the logs to ensure everything started correctly:

```bash
docker-compose logs -f
```

### 5. Seed Sample Data

Once the backend is running, seed the database with sample data:

```bash
docker-compose exec backend python -m app.utils.seed_data
```

### 6. Access the Application

- Frontend: http://localhost:3000
- Backend API: http://localhost:8000
- API Documentation: http://localhost:8000/docs
- Interactive API: http://localhost:8000/redoc

## Local Development Setup

If you prefer to run the services locally without Docker:

### Backend Setup

```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

Create a `.env` file with local database settings:

```
DATABASE_URL=postgresql://postgres:postgres@localhost:5432/manufacturing_sim
SECRET_KEY=your-secret-key
ENVIRONMENT=development
```

Start PostgreSQL locally, then run:

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### Frontend Setup

```bash
cd frontend
npm install
npm run dev
```

The frontend will be available at http://localhost:3000

## Stopping the Application

```bash
docker-compose down
```

To also remove volumes (database data):

```bash
docker-compose down -v
```

## Troubleshooting

### Port Already in Use

If ports 3000, 5432, or 8000 are already in use, you can modify the port mappings in `docker-compose.yml`.

### Database Connection Issues

If the backend cannot connect to the database, ensure:
1. The database container is running: `docker-compose ps`
2. The DATABASE_URL in backend/.env matches the database service name

### Frontend Cannot Connect to Backend

Check that:
1. Backend is running and accessible at http://localhost:8000
2. CORS settings in backend allow the frontend origin
3. VITE_API_URL in frontend environment is correct

## Database Migrations

If you need to reset the database:

```bash
docker-compose down -v
docker-compose up -d
docker-compose exec backend python -m app.utils.seed_data
```

## Production Deployment

For production deployment:

1. Update the SECRET_KEY in backend/.env with a secure random string
2. Set ENVIRONMENT=production
3. Use a managed PostgreSQL database instead of the Docker container
4. Build optimized frontend: `npm run build`
5. Serve the frontend build with a web server (nginx, etc.)
6. Use a production WSGI server for FastAPI (gunicorn + uvicorn workers)

## Getting Help

- Check the API documentation at http://localhost:8000/docs
- Review the README.md for project overview
- Check Docker logs: `docker-compose logs -f [service-name]`
