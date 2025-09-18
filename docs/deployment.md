# Deployment Guide

This guide explains how to deploy the YouTube Clone application to production environments and how to set it up for local development.

## Local Development Setup

For local development without Docker, follow these steps:

### Prerequisites

1. Install Python 3.8+
2. Install Node.js 14+
3. Install Redis server
4. Install FFmpeg
5. Install PostgreSQL (optional, SQLite is used by default)

### Setup Script

Run the provided setup script:
```bash
./scripts/setup_local.sh
```

This script will:
- Create necessary directories
- Set up Python virtual environments
- Install dependencies
- Create environment files

### Manual Setup

1. **Backend Setup**:
   ```bash
   cd backend
   python -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   cp .env.example .env
   ```

2. **Frontend Setup**:
   ```bash
   cd frontend
   npm install
   ```

3. **Worker Setup**:
   ```bash
   cd worker
   python -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```

### Running the Application

You'll need to run the following components:

1. **Redis Server**:
   ```bash
   redis-server
   ```

2. **Backend API** (in a new terminal):
   ```bash
   cd backend
   source venv/bin/activate
   flask run
   ```

3. **Worker** (in a new terminal):
   ```bash
   cd worker
   source venv/bin/activate
   celery -A worker worker --loglevel=info
   ```

4. **Frontend** (in a new terminal):
   ```bash
   cd frontend
   npm start
   ```

## Production Architecture

The application consists of several services that need to be deployed:

1. **Frontend** - React application served by a web server
2. **Backend** - Flask API served by Gunicorn
3. **Worker** - Celery workers for video processing
4. **Database** - PostgreSQL
5. **Cache/Queue** - Redis
6. **Storage** - AWS S3 (or compatible service)

## Environment Configuration

### Production Environment Variables

Create a `.env.prod` file with the following variables:

```bash
# Flask App Settings
SECRET_KEY=your-production-secret-key
JWT_SECRET_KEY=your-production-jwt-secret

# Database Settings
DATABASE_URL=postgresql://user:password@your-db-host:5432/your-db-name

# Redis Settings
CELERY_BROKER_URL=redis://your-redis-host:6379/0
CELERY_RESULT_BACKEND=redis://your-redis-host:6379/0
REDIS_URL=redis://your-redis-host:6379/1

# Storage Settings (AWS S3)
STORAGE_TYPE=s3
AWS_ACCESS_KEY_ID=your-aws-access-key
AWS_SECRET_ACCESS_KEY=your-aws-secret-key
AWS_S3_BUCKET=your-s3-bucket-name
AWS_S3_REGION=us-east-1

# Upload Settings
UPLOAD_FOLDER=/app/uploads
VIDEO_PROCESSED_FOLDER=/app/videos
THUMBNAIL_FOLDER=/app/thumbnails
```

## AWS Deployment

### 1. Database (RDS)

1. Create a PostgreSQL RDS instance
2. Configure security groups to allow access from your application servers
3. Update the `DATABASE_URL` in your environment variables

### 2. Cache/Queue (ElastiCache)

1. Create a Redis ElastiCache cluster
2. Configure security groups
3. Update the Redis URLs in your environment variables

### 3. Storage (S3)

1. Create an S3 bucket for videos
2. Create another S3 bucket for thumbnails
3. Configure IAM permissions for your application servers
4. Update the AWS credentials and bucket names in your environment variables

### 4. Application Servers

You can deploy the application using several approaches:

#### Option A: EC2 Instances

1. Launch EC2 instances for:
   - Frontend server
   - Backend server
   - Worker servers (scale independently)

2. Install dependencies on each instance:
   - Python 3.8+
   - Node.js 14+
   - Redis server
   - FFmpeg
   - PostgreSQL client

3. Deploy application code to each instance

#### Option B: ECS/Fargate

1. Create ECS cluster
2. Define task definitions for each service
3. Create services for:
   - Frontend
   - Backend
   - Worker (can scale independently)

#### Option C: Elastic Beanstalk

1. Package the application for each service
2. Deploy using Elastic Beanstalk

### 5. Load Balancer

1. Create an Application Load Balancer
2. Configure routing:
   - `/api/*` routes to backend
   - All other routes to frontend
3. Configure SSL termination

### 6. CDN (CloudFront)

1. Create a CloudFront distribution
2. Configure origins:
   - Default origin: Load balancer
   - `/videos/*` origin: S3 bucket
   - `/thumbnails/*` origin: S3 bucket
3. Configure caching policies

## Scaling Considerations

### Horizontal Scaling

1. **Backend API**: Scale horizontally behind load balancer
2. **Workers**: Scale worker instances based on queue depth
3. **Database**: Use read replicas for read-heavy operations
4. **Cache**: Use Redis cluster for high availability

### Video Processing Scaling

1. Monitor Celery queue depth
2. Auto-scale worker instances based on queue length
3. Consider using spot instances for cost savings
4. Implement priority queues for different video processing tasks

## Monitoring and Logging

### Application Monitoring

1. Integrate with CloudWatch or Prometheus
2. Set up alerts for:
   - High error rates
   - Slow response times
   - Queue depth
   - Resource utilization

### Log Management

1. Centralize logs using CloudWatch Logs or ELK stack
2. Implement structured logging
3. Set up log retention policies

## Security Considerations

### Network Security

1. Use security groups to restrict access
2. Implement VPC for network isolation
3. Use private subnets for database and cache

### Application Security

1. Use HTTPS everywhere
2. Implement proper CORS policies
3. Use signed URLs for media assets
4. Regularly update dependencies

### Data Security

1. Encrypt data at rest
2. Use parameter store or secrets manager for credentials
3. Implement backup and disaster recovery

## Cost Estimation

For approximately 10,000 monthly video views:

### AWS Services

1. **EC2/RDS/ECS** - $50-100/month
2. **S3 Storage** - $5-10/month
3. **CloudFront** - $10-20/month
4. **ElastiCache** - $15-30/month
5. **Load Balancer** - $15-20/month

### Total Estimated Cost

**$100-200/month** for basic deployment

### Cost Optimization

1. Use spot instances for workers
2. Implement intelligent caching
3. Use S3 Intelligent-Tiering
4. Monitor and optimize resource usage

## Backup and Disaster Recovery

1. Implement automated database backups
2. Regularly test restore procedures
3. Use cross-region replication for critical data
4. Implement monitoring and alerting for backup failures

## CI/CD Pipeline

1. Set up automated testing
2. Implement staging environment
3. Use blue-green deployment strategy
4. Implement rollback procedures