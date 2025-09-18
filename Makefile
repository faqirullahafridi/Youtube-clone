# Makefile for YouTube Clone

# Default target
.PHONY: help
help:
	@echo "YouTube Clone - Development Commands"
	@echo ""
	@echo "Usage:"
	@echo "  make setup              Install all dependencies"
	@echo "  make start-backend      Start backend server"
	@echo "  make start-frontend     Start frontend development server"
	@echo "  make start-worker       Start Celery worker"
	@echo "  make test               Run backend tests"
	@echo "  make migrate            Run database migrations"
	@echo "  make shell-backend      Access backend virtual environment"
	@echo "  make shell-worker       Access worker virtual environment"

# Setup backend
.PHONY: setup-backend
setup-backend:
	@echo "Setting up backend environment..."
	cd backend && python -m venv venv
	cd backend && source venv/bin/activate && pip install -r requirements.txt
	@echo "Backend environment setup complete!"

# Setup frontend
.PHONY: setup-frontend
setup-frontend:
	@echo "Setting up frontend environment..."
	cd frontend && npm install
	@echo "Frontend environment setup complete!"

# Setup worker
.PHONY: setup-worker
setup-worker:
	@echo "Setting up worker environment..."
	cd worker && python -m venv venv
	cd worker && source venv/bin/activate && pip install -r requirements.txt
	@echo "Worker environment setup complete!"

# Setup all
.PHONY: setup
setup: setup-backend setup-frontend setup-worker

# Start backend
.PHONY: start-backend
start-backend:
	@echo "Starting backend server..."
	cd backend && source venv/bin/activate && flask run

# Start frontend
.PHONY: start-frontend
start-frontend:
	@echo "Starting frontend development server..."
	cd frontend && npm start

# Start worker
.PHONY: start-worker
start-worker:
	@echo "Starting Celery worker..."
	cd worker && source venv/bin/activate && celery -A worker worker --loglevel=info

# Run backend tests
.PHONY: test
test:
	@echo "Running backend tests..."
	cd backend && source venv/bin/activate && pytest

# Run database migrations
.PHONY: migrate
migrate:
	@echo "Running database migrations..."
	cd backend && source venv/bin/activate && flask db upgrade

# Access backend shell
.PHONY: shell-backend
shell-backend:
	cd backend && source venv/bin/activate && bash

# Access worker shell
.PHONY: shell-worker
shell-worker:
	cd worker && source venv/bin/activate && bash