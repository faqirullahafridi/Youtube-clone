import os
from datetime import timedelta

class Config:
    # Flask settings
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key-change-in-production'
    
    # Database settings - default to SQLite for local development
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or 'sqlite:///youtube.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # JWT settings
    JWT_SECRET_KEY = os.environ.get('JWT_SECRET_KEY') or 'jwt-secret-string-change-in-production'
    JWT_ACCESS_TOKEN_EXPIRES = timedelta(hours=1)
    JWT_REFRESH_TOKEN_EXPIRES = timedelta(days=30)
    
    # Redis settings for Celery
    CELERY_BROKER_URL = os.environ.get('CELERY_BROKER_URL') or 'redis://localhost:6379/0'
    CELERY_RESULT_BACKEND = os.environ.get('CELERY_RESULT_BACKEND') or 'redis://localhost:6379/0'
    
    # Storage settings - default to local storage for development
    STORAGE_TYPE = os.environ.get('STORAGE_TYPE') or 'local'
    LOCAL_STORAGE_PATH = os.environ.get('LOCAL_STORAGE_PATH') or '/tmp/youtube-videos'
    LOCAL_THUMBNAIL_PATH = os.environ.get('LOCAL_THUMBNAIL_PATH') or '/tmp/youtube-thumbnails'
    
    # AWS S3 settings (for production)
    AWS_ACCESS_KEY_ID = os.environ.get('AWS_ACCESS_KEY_ID') or None
    AWS_SECRET_ACCESS_KEY = os.environ.get('AWS_SECRET_ACCESS_KEY') or None
    AWS_S3_BUCKET = os.environ.get('AWS_S3_BUCKET') or None
    AWS_S3_REGION = os.environ.get('AWS_S3_REGION') or 'us-east-1'
    
    # Upload settings
    MAX_CONTENT_LENGTH = 5 * 1024 * 1024 * 1024  # 5GB max file size
    UPLOAD_FOLDER = os.environ.get('UPLOAD_FOLDER') or '/tmp/uploads'
    
    # Video processing settings
    VIDEO_PROCESSED_FOLDER = os.environ.get('VIDEO_PROCESSED_FOLDER') or '/tmp/videos'
    THUMBNAIL_FOLDER = os.environ.get('THUMBNAIL_FOLDER') or '/tmp/thumbnails'
    
    # FFmpeg settings
    FFMPEG_PATH = os.environ.get('FFMPEG_PATH') or 'ffmpeg'
    
    # Security settings
    RATELIMIT_STORAGE_URL = os.environ.get('REDIS_URL') or 'redis://localhost:6379/1'