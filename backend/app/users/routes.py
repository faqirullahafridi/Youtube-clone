from flask import request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from . import users_bp
from ..models import db, User, Channel, Subscription, Video, VideoStatus

@users_bp.route('/channels/<int:channel_id>', methods=['GET'])
def get_channel(channel_id):
    try:
        channel = Channel.query.filter_by(id=channel_id).first()
        
        if not channel:
            return jsonify({'message': 'Channel not found'}), 404
        
        # Get channel videos
        videos = Video.query.filter_by(
            channel_id=channel_id,
            status=VideoStatus.PUBLISHED
        ).order_by(Video.created_at.desc()).limit(10).all()
        
        # Format videos
        video_list = []
        for video in videos:
            video_list.append({
                'id': video.id,
                'title': video.title,
                'description': video.description,
                'slug': video.slug,
                'duration': video.duration,
                'view_count': video.view_count,
                'like_count': video.like_count,
                'created_at': video.created_at.isoformat(),
                'thumbnails': [
                    {
                        'url': thumb.url,
                        'is_custom': thumb.is_custom
                    } for thumb in video.thumbnails
                ]
            })
        
        # Format response
        response = {
            'id': channel.id,
            'name': channel.name,
            'description': channel.description,
            'banner_url': channel.banner_url,
            'subscribers_count': channel.subscribers_count,
            'created_at': channel.created_at.isoformat(),
            'owner': {
                'id': channel.user.id,
                'username': channel.user.username,
                'display_name': channel.user.display_name,
                'avatar_url': channel.user.avatar_url
            },
            'videos': video_list
        }
        
        return jsonify({'channel': response}), 200
        
    except Exception as e:
        return jsonify({'message': 'Failed to fetch channel', 'error': str(e)}), 500

@users_bp.route('/channels', methods=['POST'])
@jwt_required()
def create_channel():
    try:
        current_user_id = get_jwt_identity()
        user = User.query.get(current_user_id)
        
        if not user:
            return jsonify({'message': 'User not found'}), 404
        
        # Check if user already has a channel
        if user.channel:
            return jsonify({'message': 'User already has a channel'}), 400
        
        data = request.get_json()
        
        # Validate input
        if not data or not data.get('name'):
            return jsonify({'message': 'Channel name is required'}), 400
        
        # Create channel
        channel = Channel(
            user_id=user.id,
            name=data['name'],
            description=data.get('description', '')
        )
        
        db.session.add(channel)
        db.session.commit()
        
        return jsonify({
            'message': 'Channel created successfully',
            'channel': {
                'id': channel.id,
                'name': channel.name,
                'description': channel.description,
                'subscribers_count': channel.subscribers_count,
                'created_at': channel.created_at.isoformat()
            }
        }), 201
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'message': 'Failed to create channel', 'error': str(e)}), 500

@users_bp.route('/subscriptions/<int:channel_id>', methods=['POST'])
@jwt_required()
def subscribe_to_channel(channel_id):
    try:
        current_user_id = get_jwt_identity()
        
        # Check if channel exists
        channel = Channel.query.filter_by(id=channel_id).first()
        if not channel:
            return jsonify({'message': 'Channel not found'}), 404
        
        # Check if user is trying to subscribe to their own channel
        if channel.user_id == current_user_id:
            return jsonify({'message': 'Cannot subscribe to your own channel'}), 400
        
        # Check if subscription already exists
        existing_subscription = Subscription.query.filter_by(
            user_id=current_user_id,
            channel_id=channel_id
        ).first()
        
        if existing_subscription:
            # Unsubscribe
            db.session.delete(existing_subscription)
            channel.subscribers_count -= 1
            action = 'unsubscribed'
        else:
            # Subscribe
            subscription = Subscription(
                user_id=current_user_id,
                channel_id=channel_id
            )
            db.session.add(subscription)
            channel.subscribers_count += 1
            action = 'subscribed'
        
        db.session.commit()
        
        return jsonify({
            'message': f'Successfully {action} to channel',
            'subscribers_count': channel.subscribers_count
        }), 200
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'message': 'Failed to subscribe to channel', 'error': str(e)}), 500

@users_bp.route('/subscriptions', methods=['GET'])
@jwt_required()
def get_subscriptions():
    try:
        current_user_id = get_jwt_identity()
        
        # Get user's subscriptions
        subscriptions = Subscription.query.filter_by(user_id=current_user_id).all()
        
        # Get channels from subscriptions
        channel_ids = [sub.channel_id for sub in subscriptions]
        channels = Channel.query.filter(Channel.id.in_(channel_ids)).all()
        
        # Format response
        channel_list = []
        for channel in channels:
            channel_list.append({
                'id': channel.id,
                'name': channel.name,
                'description': channel.description,
                'banner_url': channel.banner_url,
                'subscribers_count': channel.subscribers_count,
                'avatar_url': channel.user.avatar_url,
                'created_at': channel.created_at.isoformat()
            })
        
        return jsonify({'channels': channel_list}), 200
        
    except Exception as e:
        return jsonify({'message': 'Failed to fetch subscriptions', 'error': str(e)}), 500