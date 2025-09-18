#!/bin/bash

# Setup script for local development without Docker

echo "Setting up YouTube Clone for local development..."

# Create necessary directories
echo "Creating directories..."
mkdir -p /tmp/youtube-videos
mkdir -p /tmp/youtube-thumbnails
mkdir -p /tmp/uploads
mkdir -p /tmp/videos
mkdir -p /tmp/thumbnails

echo "Directories created:"
echo "  - /tmp/youtube-videos"
echo "  - /tmp/youtube-thumbnails"
echo "  - /tmp/uploads"
echo "  - /tmp/videos"
echo "  - /tmp/thumbnails"

# Setup backend
echo "Setting up backend..."
cd backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
echo "Backend setup complete!"

# Setup worker
echo "Setting up worker..."
cd ../worker
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
echo "Worker setup complete!"

# Setup frontend
echo "Setting up frontend..."
cd ../frontend
npm install
echo "Frontend setup complete!"

echo ""
echo "Local development environment setup complete!"
echo ""
echo "To start the application, open three terminal windows:"
echo ""
echo "Terminal 1 - Start Redis server:"
echo "  redis-server"
echo ""
echo "Terminal 2 - Start backend and worker:"
echo "  cd backend && source venv/bin/activate && flask run"
echo ""
echo "Terminal 3 - Start worker:"
echo "  cd worker && source venv/bin/activate && celery -A worker worker --loglevel=info"
echo ""
echo "Terminal 4 - Start frontend:"
echo "  cd frontend && npm start"
echo ""
echo "Make sure you have Redis, PostgreSQL (optional), and FFmpeg installed on your system."