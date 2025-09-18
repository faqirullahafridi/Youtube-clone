#!/bin/bash

# Startup script for YouTube Clone development environment

echo "Starting YouTube Clone development environment..."

# Start Docker Compose services
echo "Starting Docker services..."
docker-compose up -d db redis minio

# Wait for services to be ready
echo "Waiting for services to start..."
sleep 10

# Initialize MinIO buckets
echo "Initializing MinIO buckets..."
docker-compose exec backend python /app/scripts/init_minio.py

# Run database migrations
echo "Running database migrations..."
docker-compose exec backend flask db upgrade

echo "Development environment is ready!"
echo "Access the application at http://localhost:3000"