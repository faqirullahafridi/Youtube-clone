# Video Processing Workflow

This document describes the video processing workflow in the YouTube Clone application.

## Overview

The video processing workflow consists of several steps that transform an uploaded video into a streamable format with multiple resolutions and adaptive bitrate streaming capabilities.

## Workflow Steps

### 1. Video Upload

1. User initiates upload through the frontend
2. Frontend requests upload session from backend
3. Backend creates video record and returns signed upload URL
4. Frontend uploads video directly to storage (MinIO/S3)

### 2. Upload Completion

1. Frontend notifies backend when upload is complete
2. Backend updates video status to "processing"
3. Backend queues video processing task to Celery

### 3. Video Processing (Celery Worker)

The Celery worker performs the following steps:

#### a. Video Download
- Download original video from storage to local filesystem

#### b. Metadata Extraction
- Extract video duration, resolution, bitrate, codec information
- Update video record with metadata

#### c. Transcoding
- Transcode video to multiple resolutions:
  - 1080p (Full HD)
  - 720p (HD)
  - 480p (SD)
  - 360p (Low Quality)
- Each resolution is saved as a separate file

#### d. HLS Segment Generation
- Split each transcoded video into HLS segments (typically 2-10 seconds each)
- Generate HLS playlist (.m3u8) for each resolution
- Generate master playlist that references all resolution playlists

#### e. Thumbnail Generation
- Extract keyframes at regular intervals (e.g., every 30 seconds)
- Generate thumbnails from keyframes
- Allow user to upload custom thumbnail as alternative

#### f. Upload Processed Files
- Upload transcoded videos, HLS segments, and playlists back to storage
- Upload thumbnails to thumbnail storage

#### g. Database Update
- Update video record with processed file URLs
- Update video status to "published"
- Store thumbnail URLs

### 4. Video Playback

1. User requests video page
2. Frontend requests video metadata from backend
3. Backend returns video details including HLS master playlist URL
4. Frontend loads HLS playlist and segments using HTML5 video player
5. Video is streamed directly from storage through CDN

## Technical Implementation

### FFmpeg Commands

The worker uses FFmpeg for video processing with commands similar to:

```bash
# Transcoding to multiple resolutions
ffmpeg -i input.mp4 -vf "scale=1920:1080" -c:v libx264 -preset fast -crf 23 -c:a aac -b:a 128k output_1080p.mp4
ffmpeg -i input.mp4 -vf "scale=1280:720" -c:v libx264 -preset fast -crf 23 -c:a aac -b:a 128k output_720p.mp4
ffmpeg -i input.mp4 -vf "scale=854:480" -c:v libx264 -preset fast -crf 23 -c:a aac -b:a 128k output_480p.mp4
ffmpeg -i input.mp4 -vf "scale=640:360" -c:v libx264 -preset fast -crf 23 -c:a aac -b:a 128k output_360p.mp4

# HLS segment generation
ffmpeg -i output_1080p.mp4 -profile:v baseline -level 3.0 -start_number 0 -hls_time 10 -hls_list_size 0 -f hls output_1080p.m3u8
```

### Storage Structure

Processed files are organized in storage as follows:

```
/videos/
├── {video_id}/
│   ├── master.m3u8              # Master playlist
│   ├── 1080p.m3u8               # 1080p playlist
│   ├── 1080p_00001.ts           # 1080p segments
│   ├── 1080p_00002.ts
│   ├── 720p.m3u8                # 720p playlist
│   ├── 720p_00001.ts            # 720p segments
│   ├── 720p_00002.ts
│   ├── 480p.m3u8                # 480p playlist
│   ├── 480p_00001.ts            # 480p segments
│   ├── 480p_00002.ts
│   ├── 360p.m3u8                # 360p playlist
│   ├── 360p_00001.ts            # 360p segments
│   └── 360p_00002.ts
```

### Error Handling

The worker implements comprehensive error handling:

1. **Network Errors**: Retry failed downloads/uploads with exponential backoff
2. **Processing Errors**: Log detailed error information and mark video as failed
3. **Storage Errors**: Handle quota limits and permission issues
4. **Validation**: Verify file integrity and format compatibility

### Scalability

The video processing system is designed to scale:

1. **Horizontal Scaling**: Multiple worker instances can process videos in parallel
2. **Priority Queues**: Critical videos can be processed with higher priority
3. **Resource Management**: Workers can be configured with appropriate CPU/memory limits
4. **Monitoring**: Queue depth and processing times are monitored for scaling decisions

## Future Improvements

### Performance Optimizations

1. **GPU Acceleration**: Use GPU-enabled instances for faster transcoding
2. **Distributed Processing**: Split large videos into chunks for parallel processing
3. **Caching**: Cache commonly used FFmpeg configurations

### Advanced Features

1. **Auto Captions**: Integrate speech-to-text for automatic caption generation
2. **Content Analysis**: Detect scene changes, objects, and faces for smart thumbnails
3. **Quality Metrics**: Calculate video quality metrics for adaptive streaming optimization

### Cost Optimization

1. **Spot Instances**: Use spot instances for worker nodes to reduce costs
2. **Intelligent Processing**: Skip unnecessary processing for already optimized videos
3. **Storage Tiering**: Move older videos to cheaper storage tiers