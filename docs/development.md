# Development Setup Guide

This guide explains how to set up the YouTube Clone application for local development without Docker.

## Prerequisites

Before you begin, ensure you have the following installed:

1. Python 3.8+
2. Node.js 14+
3. Git
4. Redis server
5. FFmpeg
6. PostgreSQL (optional, can use SQLite for development)
7. Code editor (VS Code recommended)

## Quick Start (Local Development)

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd youtube-clone
   ```

2. Run the setup script:
   ```bash
   ./scripts/setup_local.sh
   ```

3. Start the required services:
   - Redis server
   - PostgreSQL (if using PostgreSQL instead of SQLite)

4. Start the application components in separate terminals:
   - Backend API
   - Celery worker
   - Frontend

## Project Structure

```
youtube-clone/
├── backend/           # Flask API server
│   ├── app/           # Application code
│   │   ├── auth/      # Authentication module
│   │   ├── videos/    # Video management module
│   │   ├── users/     # User management module
│   │   ├── admin/     # Admin module
│   │   └── models.py  # Database models
│   ├── migrations/    # Database migrations
│   ├── tests/         # Unit and integration tests
│   ├── docs/          # API documentation
│   ├── app.py         # Main application file
│   ├── config.py      # Configuration
│   ├── requirements.txt
│   └── venv/          # Python virtual environment
├── frontend/          # React frontend
│   ├── src/           # Source code
│   ├── public/        # Static assets
│   ├── package.json
│   └── node_modules/  # Node.js dependencies
├── worker/            # Celery workers
│   ├── worker.py      # Worker implementation
│   ├── requirements.txt
│   └── venv/          # Python virtual environment
├── docs/              # Documentation
├── scripts/           # Setup and utility scripts
├── .env.example       # Example environment file
└── README.md
```

## Backend Development

### Setting Up Backend

1. Navigate to the backend directory:
   ```bash
   cd backend
   ```

2. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Copy the example environment file:
   ```bash
   cp .env.example .env
   ```

5. Update the `.env` file with your local configuration if needed.

### Running Backend Locally

1. Ensure Redis server is running:
   ```bash
   redis-server
   ```

2. Run the development server:
   ```bash
   flask run
   ```

### Database Migrations

1. Create a new migration:
   ```bash
   flask db migrate -m "Description of changes"
   ```

2. Apply migrations:
   ```bash
   flask db upgrade
   ```

### Running Tests

1. Run all tests:
   ```bash
   pytest
   ```

2. Run specific test file:
   ```bash
   pytest tests/test_auth.py
   ```

## Frontend Development

### Setting Up Frontend

1. Navigate to the frontend directory:
   ```bash
   cd frontend
   ```

2. Install dependencies:
   ```bash
   npm install
   ```

### Running Frontend Locally

1. Start the development server:
   ```bash
   npm start
   ```

### Building for Production

1. Build the application:
   ```bash
   npm run build
   ```

## Worker Development

### Setting Up Worker

1. Navigate to the worker directory:
   ```bash
   cd worker
   ```

2. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

### Running Worker Locally

1. Ensure Redis server is running:
   ```bash
   redis-server
   ```

2. Run the worker:
   ```bash
   celery -A worker worker --loglevel=info
   ```

## Environment Variables

The following environment variables can be configured in the `.env` file:

### Flask App Settings
- `SECRET_KEY` - Secret key for Flask
- `JWT_SECRET_KEY` - Secret key for JWT tokens

### Database Settings
- `DATABASE_URL` - Database connection URL (defaults to SQLite)

### Redis Settings
- `CELERY_BROKER_URL` - Redis URL for Celery broker
- `CELERY_RESULT_BACKEND` - Redis URL for Celery results

### Storage Settings
- `STORAGE_TYPE` - Storage type (local or s3)
- `LOCAL_STORAGE_PATH` - Local path for video storage
- `LOCAL_THUMBNAIL_PATH` - Local path for thumbnail storage

### AWS S3 Settings (for production)
- `AWS_ACCESS_KEY_ID` - AWS access key
- `AWS_SECRET_ACCESS_KEY` - AWS secret key
- `AWS_S3_BUCKET` - S3 bucket for videos
- `AWS_S3_REGION` - AWS region

## Common Development Tasks

### Adding a New API Endpoint

1. Create a new route in the appropriate module (e.g., `app/videos/routes.py`)
2. Register the route in the module's `__init__.py` file
3. Add the blueprint to `app.py` if it's a new module
4. Write tests for the new endpoint

### Adding a New Database Model

1. Define the model in `app/models.py`
2. Create a migration:
   ```bash
   flask db migrate -m "Add new model"
   ```
3. Apply the migration:
   ```bash
   flask db upgrade
   ```

### Adding a New Worker Task

1. Define the task in `worker/worker.py`
2. Call the task from the backend using:
   ```python
   from worker.worker import celery_app
   celery_app.send_task('task_name', args=[arg1, arg2])
   ```

## Troubleshooting

### Common Issues

1. **Redis connection failed**: Ensure Redis server is running

2. **Database connection failed**: Ensure the database service is running and credentials are correct

3. **Missing environment variables**: Copy `.env.example` to `.env` and configure variables

4. **Port already in use**: Change ports in configuration files

### Useful Commands

1. Activate backend virtual environment:
   ```bash
   cd backend
   source venv/bin/activate
   ```

2. Activate worker virtual environment:
   ```bash
   cd worker
   source venv/bin/activate
   ```

3. Check Redis status:
   ```bash
   redis-cli ping
   ```

## Code Quality

### Python Code Style

Follow PEP 8 guidelines. Use `flake8` for linting:

```bash
flake8 backend/
```

### TypeScript Code Style

Follow Airbnb JavaScript style guide. Use ESLint for linting:

```bash
cd frontend
npm run lint
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Write tests for new functionality
5. Run all tests to ensure nothing is broken
6. Submit a pull request