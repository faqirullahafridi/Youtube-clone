# System Architecture

## Overview

The YouTube Clone application follows a microservices architecture with separate services for the frontend, backend API, video processing workers, database, cache, and storage. All services are containerized using Docker and orchestrated with Docker Compose.

## Architecture Diagram

```mermaid
graph TB
    subgraph "Client"
        A[Web Browser]
    end

    subgraph "Reverse Proxy"
        B[Nginx]
    end

    subgraph "Frontend"
        C[React App]
    end

    subgraph "Backend"
        D[Flask API]
    end

    subgraph "Workers"
        E[Celery Workers]
    end

    subgraph "Data Layer"
        F[PostgreSQL]
        G[Redis]
        H[MinIO/S3]
    end

    A --> B
    B --> C
    B --> D
    D --> F
    D --> G
    D --> H
    E --> F
    E --> G
    E --> H
    D -.-> E
```

## Component Details

### 1. Client (Web Browser)

The client is a modern web browser that accesses the application through the reverse proxy.

### 2. Reverse Proxy (Nginx)

Nginx serves as the entry point for all client requests and handles:

- SSL termination
- Static file serving (for better performance)
- Request routing to appropriate services
- Load balancing (in production)
- Rate limiting and security headers

### 3. Frontend (React)

The frontend is a single-page application built with React and TypeScript that provides:

- User interface for all application features
- Responsive design for desktop and mobile
- State management using React hooks
- API communication with the backend
- Client-side routing

### 4. Backend (Flask API)

The backend is a RESTful API built with Flask that handles:

- User authentication and authorization
- Video management (upload, metadata, search)
- User and channel management
- Social features (likes, comments, subscriptions)
- Admin functionality
- Task queuing for video processing

#### Key Flask Extensions Used

- **Flask-SQLAlchemy**: ORM for database interactions
- **Flask-Migrate**: Database migration management
- **Flask-JWT-Extended**: JWT-based authentication
- **Flask-CORS**: Cross-origin resource sharing
- **Flask-Limiter**: Rate limiting
- **Flask-RESTful**: REST API framework

### 5. Workers (Celery)

Celery workers handle long-running background tasks:

- Video transcoding using FFmpeg
- Thumbnail generation
- Metadata extraction
- HLS playlist generation

Workers are designed to be scalable and can be deployed independently from the API.

### 6. Data Layer

#### PostgreSQL Database

Stores all relational data including:

- User accounts and profiles
- Video metadata
- Comments and likes
- Subscriptions
- Reports and moderation data

#### Redis

Used for:

- Celery task queue
- Celery result backend
- Caching frequently accessed data
- Rate limiting

#### MinIO/S3 Storage

Object storage for:

- Original video uploads
- Transcoded video renditions
- HLS segments
- Thumbnails
- Static assets

## Data Flow

### User Registration/Login

1. User submits registration/login form
2. Frontend sends request to `/api/auth/register` or `/api/auth/login`
3. Backend validates credentials and creates JWT tokens
4. Frontend stores tokens and uses them for authenticated requests

### Video Upload

1. User initiates upload through frontend
2. Frontend requests upload session from `/api/videos/upload-session`
3. Backend creates video record and returns upload URL
4. Frontend uploads video file directly to storage (MinIO/S3)
5. Frontend notifies backend when upload is complete
6. Backend queues video processing task
7. Celery worker processes video (transcoding, thumbnails, metadata)
8. Worker updates video record with processed file URLs

### Video Playback

1. User navigates to video page
2. Frontend requests video metadata from `/api/videos/{id}`
3. Backend returns video details including HLS playlist URL
4. Frontend loads HLS playlist and video segments
5. Video is streamed directly from storage through CDN

### Social Features

1. User performs action (like, comment, subscribe)
2. Frontend sends request to appropriate API endpoint
3. Backend updates database and returns updated counts
4. Frontend updates UI with new information

## Security Considerations

### Authentication

- JWT tokens for stateless authentication
- Secure password hashing with bcrypt
- Token refresh mechanism
- Role-based access control

### Data Protection

- HTTPS encryption for all communications
- Signed URLs for media assets
- Input validation and sanitization
- Rate limiting to prevent abuse

### Infrastructure Security

- Private networks for internal services
- Proper firewall rules
- Regular security updates
- Monitoring and logging

## Scalability Features

### Horizontal Scaling

- Stateless API services
- Load-balanced frontend and backend
- Independently scalable worker pools
- Database read replicas for read-heavy operations

### Caching

- Redis for session storage
- CDN for static assets and video content
- Application-level caching for frequently accessed data

### Database Optimization

- Proper indexing for search and queries
- Connection pooling
- Read replicas for scaling reads
- Query optimization

## Monitoring and Observability

### Logging

- Structured logging in all services
- Centralized log aggregation
- Log retention policies

### Metrics

- Application performance metrics
- Database performance
- Worker queue depth
- Resource utilization

### Error Tracking

- Exception tracking and reporting
- Performance monitoring
- Alerting for critical issues

## Deployment Options

### Development

- Docker Compose for local development
- All services running on a single machine
- MinIO for local storage

### Production

- Container orchestration (Kubernetes, ECS, etc.)
- Managed services (RDS, ElastiCache, S3)
- Load balancers and auto-scaling
- CDN for content delivery