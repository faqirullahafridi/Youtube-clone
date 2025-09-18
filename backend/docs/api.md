# YouTube Clone API Documentation

## Authentication

### Register
```
POST /api/auth/register
```

**Request Body:**
```json
{
  "email": "user@example.com",
  "username": "username",
  "password": "password"
}
```

**Response:**
```json
{
  "message": "User registered successfully",
  "user": {
    "id": 1,
    "email": "user@example.com",
    "username": "username",
    "display_name": "username"
  },
  "access_token": "eyJ0eXAi...",
  "refresh_token": "eyJ0eXAi..."
}
```

### Login
```
POST /api/auth/login
```

**Request Body:**
```json
{
  "email": "user@example.com",
  "password": "password"
}
```

**Response:**
```json
{
  "message": "Login successful",
  "user": {
    "id": 1,
    "email": "user@example.com",
    "username": "username",
    "display_name": "username",
    "role": "user"
  },
  "access_token": "eyJ0eXAi...",
  "refresh_token": "eyJ0eXAi..."
}
```

### Refresh Token
```
POST /api/auth/refresh
```

**Headers:**
```
Authorization: Bearer <refresh_token>
```

**Response:**
```json
{
  "access_token": "eyJ0eXAi..."
}
```

### Get Profile
```
GET /api/auth/profile
```

**Headers:**
```
Authorization: Bearer <access_token>
```

**Response:**
```json
{
  "user": {
    "id": 1,
    "email": "user@example.com",
    "username": "username",
    "display_name": "username",
    "bio": null,
    "avatar_url": null,
    "role": "user",
    "created_at": "2023-01-01T00:00:00"
  }
}
```

## Videos

### List Videos
```
GET /api/videos
```

**Query Parameters:**
- `page` (int, default: 1) - Page number
- `per_page` (int, default: 10, max: 100) - Videos per page
- `sort` (string, default: "newest") - Sort order: "newest", "popular", "trending"
- `search` (string) - Search query

**Response:**
```json
{
  "videos": [
    {
      "id": 1,
      "title": "Video Title",
      "description": "Video description",
      "slug": "video-title-uuid",
      "duration": 300,
      "view_count": 1000,
      "like_count": 50,
      "created_at": "2023-01-01T00:00:00",
      "channel": {
        "id": 1,
        "name": "Channel Name",
        "avatar_url": "https://example.com/avatar.jpg"
      },
      "thumbnails": [
        {
          "url": "https://example.com/thumbnail.jpg",
          "is_custom": false
        }
      ]
    }
  ],
  "pagination": {
    "page": 1,
    "per_page": 10,
    "total": 100,
    "pages": 10
  }
}
```

### Create Upload Session
```
POST /api/videos/upload-session
```

**Headers:**
```
Authorization: Bearer <access_token>
```

**Request Body:**
```json
{
  "title": "Video Title",
  "description": "Video description"
}
```

**Response:**
```json
{
  "message": "Upload session created",
  "video_id": 1,
  "upload_url": "/api/videos/1/upload",
  "slug": "video-title-uuid"
}
```

### Get Video
```
GET /api/videos/{video_id}
```

**Response:**
```json
{
  "video": {
    "id": 1,
    "title": "Video Title",
    "description": "Video description",
    "slug": "video-title-uuid",
    "duration": 300,
    "view_count": 1000,
    "like_count": 50,
    "created_at": "2023-01-01T00:00:00",
    "hls_master_playlist_url": "https://example.com/video/master.m3u8",
    "channel": {
      "id": 1,
      "name": "Channel Name",
      "description": "Channel description",
      "banner_url": "https://example.com/banner.jpg",
      "subscribers_count": 1000,
      "avatar_url": "https://example.com/avatar.jpg"
    },
    "thumbnails": [
      {
        "url": "https://example.com/thumbnail.jpg",
        "is_custom": false
      }
    ]
  }
}
```

### Like Video
```
POST /api/videos/{video_id}/like
```

**Headers:**
```
Authorization: Bearer <access_token>
```

**Response:**
```json
{
  "message": "Video liked successfully",
  "like_count": 51
}
```

### Get Video Comments
```
GET /api/videos/{video_id}/comments
```

**Query Parameters:**
- `page` (int, default: 1) - Page number
- `per_page` (int, default: 10, max: 100) - Comments per page

**Response:**
```json
{
  "comments": [
    {
      "id": 1,
      "text": "Comment text",
      "created_at": "2023-01-01T00:00:00",
      "edited_at": null,
      "author": {
        "id": 1,
        "username": "username",
        "display_name": "Display Name",
        "avatar_url": "https://example.com/avatar.jpg"
      },
      "reply_count": 5
    }
  ],
  "pagination": {
    "page": 1,
    "per_page": 10,
    "total": 100,
    "pages": 10
  }
}
```

### Add Comment
```
POST /api/videos/{video_id}/comment
```

**Headers:**
```
Authorization: Bearer <access_token>
```

**Request Body:**
```json
{
  "text": "Comment text"
}
```

**Response:**
```json
{
  "message": "Comment added successfully",
  "comment": {
    "id": 1,
    "text": "Comment text",
    "created_at": "2023-01-01T00:00:00",
    "author": {
      "id": 1,
      "username": "username",
      "display_name": "Display Name",
      "avatar_url": "https://example.com/avatar.jpg"
    }
  }
}
```

## Users

### Get Channel
```
GET /api/users/channels/{channel_id}
```

**Response:**
```json
{
  "channel": {
    "id": 1,
    "name": "Channel Name",
    "description": "Channel description",
    "banner_url": "https://example.com/banner.jpg",
    "subscribers_count": 1000,
    "created_at": "2023-01-01T00:00:00",
    "owner": {
      "id": 1,
      "username": "username",
      "display_name": "Display Name",
      "avatar_url": "https://example.com/avatar.jpg"
    },
    "videos": [
      {
        "id": 1,
        "title": "Video Title",
        "description": "Video description",
        "slug": "video-title-uuid",
        "duration": 300,
        "view_count": 1000,
        "like_count": 50,
        "created_at": "2023-01-01T00:00:00",
        "thumbnails": [
          {
            "url": "https://example.com/thumbnail.jpg",
            "is_custom": false
          }
        ]
      }
    ]
  }
}
```

### Create Channel
```
POST /api/users/channels
```

**Headers:**
```
Authorization: Bearer <access_token>
```

**Request Body:**
```json
{
  "name": "Channel Name",
  "description": "Channel description"
}
```

**Response:**
```json
{
  "message": "Channel created successfully",
  "channel": {
    "id": 1,
    "name": "Channel Name",
    "description": "Channel description",
    "subscribers_count": 0,
    "created_at": "2023-01-01T00:00:00"
  }
}
```

### Subscribe to Channel
```
POST /api/users/subscriptions/{channel_id}
```

**Headers:**
```
Authorization: Bearer <access_token>
```

**Response:**
```json
{
  "message": "Successfully subscribed to channel",
  "subscribers_count": 1001
}
```

### Get Subscriptions
```
GET /api/users/subscriptions
```

**Headers:**
```
Authorization: Bearer <access_token>
```

**Response:**
```json
{
  "channels": [
    {
      "id": 1,
      "name": "Channel Name",
      "description": "Channel description",
      "banner_url": "https://example.com/banner.jpg",
      "subscribers_count": 1000,
      "avatar_url": "https://example.com/avatar.jpg",
      "created_at": "2023-01-01T00:00:00"
    }
  ]
}
```

## Admin

### Get Reports
```
GET /api/admin/reports
```

**Headers:**
```
Authorization: Bearer <access_token>
```

**Query Parameters:**
- `page` (int, default: 1) - Page number
- `per_page` (int, default: 10, max: 100) - Reports per page
- `status` (string, default: "pending") - Report status: "pending", "resolved", "dismissed"

**Response:**
```json
{
  "reports": [
    {
      "id": 1,
      "target_type": "video",
      "target_id": 1,
      "target_info": {
        "id": 1,
        "title": "Video Title",
        "slug": "video-title-uuid"
      },
      "reason": "Inappropriate content",
      "status": "pending",
      "created_at": "2023-01-01T00:00:00",
      "reporter": {
        "id": 2,
        "username": "reporter"
      }
    }
  ],
  "pagination": {
    "page": 1,
    "per_page": 10,
    "total": 100,
    "pages": 10
  }
}
```

### Resolve Report
```
POST /api/admin/reports/{report_id}/resolve
```

**Headers:**
```
Authorization: Bearer <access_token>
```

**Request Body:**
```json
{
  "action": "remove"  // "remove", "hide", "ban", "none"
}
```

**Response:**
```json
{
  "message": "Report resolved successfully",
  "report": {
    "id": 1,
    "status": "resolved"
  }
}
```

### Dismiss Report
```
POST /api/admin/reports/{report_id}/dismiss
```

**Headers:**
```
Authorization: Bearer <access_token>
```

**Response:**
```json
{
  "message": "Report dismissed successfully",
  "report": {
    "id": 1,
    "status": "dismissed"
  }
}