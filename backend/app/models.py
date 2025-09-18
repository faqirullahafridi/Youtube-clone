from datetime import datetime
import enum
import sys
import os

# Import db from application.py
# Add the backend directory to sys.path
backend_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if backend_dir not in sys.path:
    sys.path.insert(0, backend_dir)

from application import db

class UserRole(enum.Enum):
    USER = "user"
    MODERATOR = "moderator"
    ADMIN = "admin"

class User(db.Model):
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(120), unique=True, nullable=False)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password_hash = db.Column(db.String(128), nullable=False)
    display_name = db.Column(db.String(100), nullable=True)
    bio = db.Column(db.Text, nullable=True)
    avatar_url = db.Column(db.String(255), nullable=True)
    role = db.Column(db.Enum(UserRole), default=UserRole.USER, nullable=False)
    is_verified = db.Column(db.Boolean, default=False, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)
    
    # Relationships
    channel = db.relationship('Channel', backref='user', uselist=False, cascade='all, delete-orphan')
    videos = db.relationship('Video', backref='uploader', lazy=True)
    comments = db.relationship('Comment', backref='author', lazy=True)
    subscriptions = db.relationship('Subscription', foreign_keys='Subscription.user_id', backref='subscriber', lazy=True)
    liked_videos = db.relationship('VideoLike', backref='user', lazy=True)
    watch_history = db.relationship('WatchHistory', backref='user', lazy=True)
    reports = db.relationship('Report', foreign_keys='Report.reporter_user_id', backref='reporter', lazy=True)

class Channel(db.Model):
    __tablename__ = 'channels'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), unique=True, nullable=False)
    name = db.Column(db.String(100), nullable=False)
    banner_url = db.Column(db.String(255), nullable=True)
    description = db.Column(db.Text, nullable=True)
    subscribers_count = db.Column(db.Integer, default=0, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)
    
    # Relationships
    videos = db.relationship('Video', backref='channel', lazy=True)
    subscribers = db.relationship('Subscription', foreign_keys='Subscription.channel_id', backref='channel', lazy=True)

class VideoStatus(enum.Enum):
    PROCESSING = "processing"
    PUBLISHED = "published"
    REMOVED = "removed"
    PRIVATE = "private"

class Video(db.Model):
    __tablename__ = 'videos'
    
    id = db.Column(db.Integer, primary_key=True)
    channel_id = db.Column(db.Integer, db.ForeignKey('channels.id'), nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text, nullable=True)
    slug = db.Column(db.String(255), unique=True, nullable=False)
    status = db.Column(db.Enum(VideoStatus), default=VideoStatus.PROCESSING, nullable=False)
    original_url = db.Column(db.String(255), nullable=True)
    hls_master_playlist_url = db.Column(db.String(255), nullable=True)
    duration = db.Column(db.Integer, nullable=True)  # Duration in seconds
    view_count = db.Column(db.Integer, default=0, nullable=False)
    like_count = db.Column(db.Integer, default=0, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)
    tags = db.Column(db.Text, nullable=True)  # Comma-separated tags
    
    # Relationships
    comments = db.relationship('Comment', backref='video', lazy=True)
    likes = db.relationship('VideoLike', backref='video', lazy=True)
    thumbnails = db.relationship('Thumbnail', backref='video', lazy=True)
    watch_history = db.relationship('WatchHistory', backref='video', lazy=True)
    # Remove the reports relationship as it's causing issues

class Thumbnail(db.Model):
    __tablename__ = 'thumbnails'
    
    id = db.Column(db.Integer, primary_key=True)
    video_id = db.Column(db.Integer, db.ForeignKey('videos.id'), nullable=False)
    url = db.Column(db.String(255), nullable=False)
    is_custom = db.Column(db.Boolean, default=False, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)

class CommentStatus(enum.Enum):
    ACTIVE = "active"
    HIDDEN = "hidden"
    DELETED = "deleted"

class Comment(db.Model):
    __tablename__ = 'comments'
    
    id = db.Column(db.Integer, primary_key=True)
    video_id = db.Column(db.Integer, db.ForeignKey('videos.id'), nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    parent_comment_id = db.Column(db.Integer, db.ForeignKey('comments.id'), nullable=True)
    text = db.Column(db.Text, nullable=False)
    edited_at = db.Column(db.DateTime, nullable=True)
    status = db.Column(db.Enum(CommentStatus), default=CommentStatus.ACTIVE, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    
    # Relationships
    replies = db.relationship('Comment', backref=db.backref('parent', remote_side=[id]), lazy=True)

class Subscription(db.Model):
    __tablename__ = 'subscriptions'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    channel_id = db.Column(db.Integer, db.ForeignKey('channels.id'), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    
    # Ensure a user can only subscribe to a channel once
    __table_args__ = (db.UniqueConstraint('user_id', 'channel_id'),)

class VideoLike(db.Model):
    __tablename__ = 'video_likes'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    video_id = db.Column(db.Integer, db.ForeignKey('videos.id'), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    
    # Ensure a user can only like a video once
    __table_args__ = (db.UniqueConstraint('user_id', 'video_id'),)

class WatchHistory(db.Model):
    __tablename__ = 'watch_history'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    video_id = db.Column(db.Integer, db.ForeignKey('videos.id'), nullable=False)
    watched_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    seconds_watched = db.Column(db.Integer, default=0, nullable=False)
    
    # Ensure a user can only have one watch history entry per video
    __table_args__ = (db.UniqueConstraint('user_id', 'video_id'),)

class ReportTargetType(enum.Enum):
    VIDEO = "video"
    COMMENT = "comment"
    USER = "user"

class ReportStatus(enum.Enum):
    PENDING = "pending"
    RESOLVED = "resolved"
    DISMISSED = "dismissed"

class Report(db.Model):
    __tablename__ = 'reports'
    
    id = db.Column(db.Integer, primary_key=True)
    reporter_user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    target_type = db.Column(db.Enum(ReportTargetType), nullable=False)
    target_id = db.Column(db.Integer, nullable=False)  # ID of the reported item
    reason = db.Column(db.Text, nullable=False)
    status = db.Column(db.Enum(ReportStatus), default=ReportStatus.PENDING, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    resolved_at = db.Column(db.DateTime, nullable=True)
    
    # Add relationship to video when target_type is VIDEO
    # This is a manual relationship, not using foreign keys