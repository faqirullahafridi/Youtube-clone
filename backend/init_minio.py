#!/usr/bin/env python
"""
Script to initialize MinIO buckets for development.
"""
import boto3
from botocore.exceptions import ClientError
import os

# MinIO configuration
MINIO_ENDPOINT = os.environ.get('MINIO_ENDPOINT', 'http://localhost:9000')
MINIO_ACCESS_KEY = os.environ.get('MINIO_ACCESS_KEY', 'minioadmin')
MINIO_SECRET_KEY = os.environ.get('MINIO_SECRET_KEY', 'minioadmin')
MINIO_BUCKET = os.environ.get('MINIO_BUCKET', 'youtube-videos')
MINIO_THUMBNAIL_BUCKET = os.environ.get('MINIO_THUMBNAIL_BUCKET', 'youtube-thumbnails')

def create_bucket(s3_client, bucket_name):
    """Create a bucket if it doesn't exist."""
    try:
        s3_client.head_bucket(Bucket=bucket_name)
        print(f"Bucket '{bucket_name}' already exists")
    except ClientError as e:
        error_code = int(e.response['Error']['Code'])
        if error_code == 404:
            # Bucket doesn't exist, create it
            s3_client.create_bucket(Bucket=bucket_name)
            print(f"Bucket '{bucket_name}' created successfully")
        else:
            # Some other error
            print(f"Error checking bucket '{bucket_name}': {e}")
            return False
    return True

def main():
    """Main function to initialize MinIO buckets."""
    try:
        # Create S3 client
        s3_client = boto3.client(
            's3',
            endpoint_url=MINIO_ENDPOINT,
            aws_access_key_id=MINIO_ACCESS_KEY,
            aws_secret_access_key=MINIO_SECRET_KEY,
            region_name='us-east-1'
        )
        
        # Create buckets
        print("Initializing MinIO buckets...")
        create_bucket(s3_client, MINIO_BUCKET)
        create_bucket(s3_client, MINIO_THUMBNAIL_BUCKET)
        print("MinIO initialization complete!")
        
    except Exception as e:
        print(f"Error initializing MinIO: {e}")
        return False
    
    return True

if __name__ == '__main__':
    main()