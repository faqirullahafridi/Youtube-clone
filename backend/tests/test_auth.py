import pytest
import json
from app import app, db
from app.models import User

@pytest.fixture
def client():
    app.config['TESTING'] = True
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
    
    with app.test_client() as client:
        with app.app_context():
            db.create_all()
        yield client

def test_register(client):
    # Test successful registration
    response = client.post('/api/auth/register', 
                          data=json.dumps({
                              'email': 'test@example.com',
                              'username': 'testuser',
                              'password': 'password123'
                          }),
                          content_type='application/json')
    
    assert response.status_code == 201
    data = json.loads(response.data)
    assert 'user' in data
    assert data['user']['email'] == 'test@example.com'
    assert 'access_token' in data

def test_login(client):
    # First register a user
    client.post('/api/auth/register',
                data=json.dumps({
                    'email': 'test@example.com',
                    'username': 'testuser',
                    'password': 'password123'
                }),
                content_type='application/json')
    
    # Test successful login
    response = client.post('/api/auth/login',
                          data=json.dumps({
                              'email': 'test@example.com',
                              'password': 'password123'
                          }),
                          content_type='application/json')
    
    assert response.status_code == 200
    data = json.loads(response.data)
    assert 'user' in data
    assert 'access_token' in data

def test_invalid_login(client):
    # Test invalid credentials
    response = client.post('/api/auth/login',
                          data=json.dumps({
                              'email': 'nonexistent@example.com',
                              'password': 'wrongpassword'
                          }),
                          content_type='application/json')
    
    assert response.status_code == 401