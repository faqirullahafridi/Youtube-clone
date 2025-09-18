import pytest
import json
from app import app, db
from app.models import User, Channel, Video, VideoStatus

@pytest.fixture
def client():
    app.config['TESTING'] = True
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
    
    with app.test_client() as client:
        with app.app_context():
            db.create_all()
        yield client

def test_list_videos(client):
    # Test empty video list
    response = client.get('/api/videos')
    assert response.status_code == 200
    data = json.loads(response.data)
    assert 'videos' in data
    assert data['videos'] == []

def test_create_upload_session(client):
    # First register and login a user
    client.post('/api/auth/register',
                data=json.dumps({
                    'email': 'test@example.com',
                    'username': 'testuser',
                    'password': 'password123'
                }),
                content_type='application/json')
    
    login_response = client.post('/api/auth/login',
                                 data=json.dumps({
                                     'email': 'test@example.com',
                                     'password': 'password123'
                                 }),
                                 content_type='application/json')
    
    login_data = json.loads(login_response.data)
    access_token = login_data['access_token']
    
    # Create a channel for the user
    with app.app_context():
        user = User.query.filter_by(email='test@example.com').first()
        channel = Channel(user_id=user.id, name='Test Channel')
        db.session.add(channel)
        db.session.commit()
    
    # Test creating upload session
    response = client.post('/api/videos/upload-session',
                          data=json.dumps({
                              'title': 'Test Video',
                              'description': 'Test video description'
                          }),
                          content_type='application/json',
                          headers={'Authorization': f'Bearer {access_token}'})
    
    assert response.status_code == 201
    data = json.loads(response.data)
    assert 'video_id' in data
    assert 'upload_url' in data
    assert 'slug' in data

def test_get_video(client):
    # Create a test video
    with app.app_context():
        user = User(email='test@example.com', username='testuser', password_hash='hash')
        channel = Channel(user_id=1, name='Test Channel')
        video = Video(
            channel_id=1,
            user_id=1,
            title='Test Video',
            description='Test video description',
            slug='test-video',
            status=VideoStatus.PUBLISHED,
            duration=300,
            view_count=0,
            like_count=0
        )
        db.session.add(user)
        db.session.add(channel)
        db.session.add(video)
        db.session.commit()
    
    # Test getting video
    response = client.get('/api/videos/1')
    assert response.status_code == 200
    data = json.loads(response.data)
    assert 'video' in data
    assert data['video']['id'] == 1
    assert data['video']['title'] == 'Test Video'