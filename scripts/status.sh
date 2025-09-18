#!/bin/bash

# Script to check the status of all Docker services

echo "Checking YouTube Clone service status..."

# Check if Docker is running
if ! docker info >/dev/null 2>&1; then
    echo "✗ Docker is not running"
    exit 1
fi

echo "✓ Docker is running"

# Check Docker Compose services
echo ""
echo "Docker Compose services status:"
docker-compose ps

echo ""
echo "Health checks:"

# Check backend API
if curl -s http://localhost:5000/health >/dev/null; then
    echo "✓ Backend API is healthy"
else
    echo "✗ Backend API is not responding"
fi

# Check if MinIO is accessible
if curl -s http://localhost:9000/minio/health/cluster >/dev/null; then
    echo "✓ MinIO is healthy"
else
    echo "✗ MinIO is not responding"
fi

# Check if Redis is accessible
if docker-compose exec redis redis-cli ping | grep -q "PONG"; then
    echo "✓ Redis is healthy"
else
    echo "✗ Redis is not responding"
fi

echo ""
echo "Service logs summary:"
echo "Backend:"
docker-compose logs --tail=10 backend
echo ""
echo "Worker:"
docker-compose logs --tail=10 worker