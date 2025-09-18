import os
import boto3
import ffmpeg
from celery import Celery
from PIL import Image
import io
import uuid
import shutil

# Initialize Celery
celery_app = Celery('video_worker')
celery_app.conf.update(
    broker_url=os.environ.get('CELERY_BROKER_URL', 'redis://localhost:6379/0'),
    result_backend=os.environ.get('CELERY_RESULT_BACKEND', 'redis://localhost:6379/0'),
    task_serializer='json',
    accept_content=['json'],
    result_serializer='json',
    timezone='UTC',
    enable_utc=True,
)

# Storage configuration
STORAGE_TYPE = os.environ.get('STORAGE_TYPE', 'local')
LOCAL_STORAGE_PATH = os.environ.get('LOCAL_STORAGE_PATH', '/tmp/youtube-videos')
LOCAL_THUMBNAIL_PATH = os.environ.get('LOCAL_THUMBNAIL_PATH', '/tmp/youtube-thumbnails')

# AWS S3 configuration
AWS_ACCESS_KEY_ID = os.environ.get('AWS_ACCESS_KEY_ID')
AWS_SECRET_ACCESS_KEY = os.environ.get('AWS_SECRET_ACCESS_KEY')
AWS_S3_BUCKET = os.environ.get('AWS_S3_BUCKET')
AWS_S3_REGION = os.environ.get('AWS_S3_REGION', 'us-east-1')

# Initialize storage client
if STORAGE_TYPE == 's3':
    s3_client = boto3.client(
        's3',
        aws_access_key_id=AWS_ACCESS_KEY_ID,
        aws_secret_access_key=AWS_SECRET_ACCESS_KEY,
        region_name=AWS_S3_REGION
    )
else:
    # Create local storage directories if they don't exist
    os.makedirs(LOCAL_STORAGE_PATH, exist_ok=True)
    os.makedirs(LOCAL_THUMBNAIL_PATH, exist_ok=True)
    s3_client = None

def save_file_local(file_path, content):
    """Save file to local storage."""
    os.makedirs(os.path.dirname(file_path), exist_ok=True)
    with open(file_path, 'wb') as f:
        f.write(content)

def save_file_s3(bucket, key, content):
    """Save file to S3 storage."""
    if s3_client:
        s3_client.put_object(Bucket=bucket, Key=key, Body=content)

@celery_app.task
def process_video(video_id, original_filename):
    """
    Process video: transcode to multiple resolutions, generate HLS segments,
    create thumbnails, and extract metadata.
    """
    try:
        print(f"Starting video processing for video ID: {video_id}")
        
        # In a real implementation, we would:
        # 1. Download the original video from storage
        # 2. Transcode to multiple resolutions (1080p, 720p, 480p, 360p)
        # 3. Generate HLS segments and master playlist
        # 4. Upload processed files back to storage
        # 5. Generate thumbnails
        # 6. Extract metadata (duration, resolution, etc.)
        # 7. Update database with processed video information
        
        # For this example, we'll simulate the process
        import time
        time.sleep(5)  # Simulate processing time
        
        if STORAGE_TYPE == 's3':
            hls_master_playlist_url = f"https://{AWS_S3_BUCKET}.s3.{AWS_S3_REGION}.amazonaws.com/videos/{video_id}/master.m3u8"
        else:
            hls_master_playlist_url = f"http://localhost:5000/videos/{video_id}/master.m3u8"
        
        # Mock thumbnails
        if STORAGE_TYPE == 's3':
            thumbnail_urls = [
                f"https://{AWS_S3_BUCKET}.s3.{AWS_S3_REGION}.amazonaws.com/thumbnails/{video_id}_1.jpg",
                f"https://{AWS_S3_BUCKET}.s3.{AWS_S3_REGION}.amazonaws.com/thumbnails/{video_id}_2.jpg",
                f"https://{AWS_S3_BUCKET}.s3.{AWS_S3_REGION}.amazonaws.com/thumbnails/{video_id}_3.jpg"
            ]
        else:
            thumbnail_urls = [
                f"http://localhost:5000/thumbnails/{video_id}_1.jpg",
                f"http://localhost:5000/thumbnails/{video_id}_2.jpg",
                f"http://localhost:5000/thumbnails/{video_id}_3.jpg"
            ]
        
        # Mock metadata
        duration = 300  # 5 minutes
        
        # Update database (in a real implementation, this would connect to the database)
        print(f"Video processing completed for video ID: {video_id}")
        print(f"HLS Master Playlist URL: {hls_master_playlist_url}")
        print(f"Thumbnails: {thumbnail_urls}")
        print(f"Duration: {duration} seconds")
        
        return {
            'status': 'success',
            'video_id': video_id,
            'hls_master_playlist_url': hls_master_playlist_url,
            'thumbnails': thumbnail_urls,
            'duration': duration
        }
        
    except Exception as e:
        print(f"Error processing video {video_id}: {str(e)}")
        return {
            'status': 'error',
            'video_id': video_id,
            'error': str(e)
        }

@celery_app.task
def generate_thumbnail(video_id, timestamp=5):
    """
    Generate thumbnail from video at specified timestamp.
    """
    try:
        print(f"Generating thumbnail for video ID: {video_id} at {timestamp}s")
        
        # In a real implementation, we would:
        # 1. Extract frame from video at specified timestamp
        # 2. Save as image file
        # 3. Upload to storage
        # 4. Update database with thumbnail URL
        
        # For this example, we'll simulate the process
        import time
        time.sleep(2)  # Simulate processing time
        
        # Mock thumbnail URL
        if STORAGE_TYPE == 's3':
            thumbnail_url = f"https://{AWS_S3_BUCKET}.s3.{AWS_S3_REGION}.amazonaws.com/thumbnails/{video_id}_{timestamp}.jpg"
        else:
            thumbnail_url = f"http://localhost:5000/thumbnails/{video_id}_{timestamp}.jpg"
        
        print(f"Thumbnail generated for video ID: {video_id}")
        print(f"Thumbnail URL: {thumbnail_url}")
        
        return {
            'status': 'success',
            'video_id': video_id,
            'thumbnail_url': thumbnail_url
        }
        
    except Exception as e:
        print(f"Error generating thumbnail for video {video_id}: {str(e)}")
        return {
            'status': 'error',
            'video_id': video_id,
            'error': str(e)
        }

if __name__ == '__main__':
    celery_app.start()