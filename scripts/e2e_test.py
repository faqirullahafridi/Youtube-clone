#!/usr/bin/env python
"""
End-to-End test script for YouTube Clone.
This script tests the complete flow:
1. User registration and login
2. Channel creation
3. Video upload session creation
4. Video listing
"""
import requests
import time
import os

# Configuration
BASE_URL = os.environ.get('BASE_URL', 'http://localhost:5000')
API_BASE = f"{BASE_URL}/api"

def test_health_check():
    """Test if the API is running."""
    try:
        response = requests.get(f"{BASE_URL}/health")
        if response.status_code == 200:
            print("✓ Health check passed")
            return True
        else:
            print(f"✗ Health check failed with status {response.status_code}")
            return False
    except requests.exceptions.ConnectionError:
        print("✗ Health check failed - API not reachable")
        return False

def test_user_registration():
    """Test user registration."""
    user_data = {
        'email': 'test@example.com',
        'username': f'testuser_{int(time.time())}',
        'password': 'password123'
    }
    
    try:
        response = requests.post(f"{API_BASE}/auth/register", json=user_data)
        if response.status_code == 201:
            data = response.json()
            print("✓ User registration successful")
            return data.get('access_token'), data.get('refresh_token')
        else:
            print(f"✗ User registration failed with status {response.status_code}")
            print(response.text)
            return None, None
    except Exception as e:
        print(f"✗ User registration failed: {e}")
        return None, None

def test_user_login():
    """Test user login."""
    login_data = {
        'email': 'test@example.com',
        'password': 'password123'
    }
    
    try:
        response = requests.post(f"{API_BASE}/auth/login", json=login_data)
        if response.status_code == 200:
            data = response.json()
            print("✓ User login successful")
            return data.get('access_token'), data.get('refresh_token')
        else:
            print(f"✗ User login failed with status {response.status_code}")
            return None, None
    except Exception as e:
        print(f"✗ User login failed: {e}")
        return None, None

def test_create_channel(access_token):
    """Test channel creation."""
    channel_data = {
        'name': 'Test Channel',
        'description': 'This is a test channel'
    }
    
    headers = {'Authorization': f'Bearer {access_token}'}
    
    try:
        response = requests.post(f"{API_BASE}/users/channels", json=channel_data, headers=headers)
        if response.status_code == 201:
            print("✓ Channel creation successful")
            return True
        else:
            print(f"✗ Channel creation failed with status {response.status_code}")
            return False
    except Exception as e:
        print(f"✗ Channel creation failed: {e}")
        return False

def test_create_upload_session(access_token):
    """Test video upload session creation."""
    video_data = {
        'title': 'Test Video',
        'description': 'This is a test video'
    }
    
    headers = {'Authorization': f'Bearer {access_token}'}
    
    try:
        response = requests.post(f"{API_BASE}/videos/upload-session", json=video_data, headers=headers)
        if response.status_code == 201:
            data = response.json()
            print("✓ Upload session creation successful")
            return data.get('video_id')
        else:
            print(f"✗ Upload session creation failed with status {response.status_code}")
            return None
    except Exception as e:
        print(f"✗ Upload session creation failed: {e}")
        return None

def test_list_videos():
    """Test video listing."""
    try:
        response = requests.get(f"{API_BASE}/videos")
        if response.status_code == 200:
            print("✓ Video listing successful")
            return True
        else:
            print(f"✗ Video listing failed with status {response.status_code}")
            return False
    except Exception as e:
        print(f"✗ Video listing failed: {e}")
        return False

def main():
    """Main E2E test function."""
    print("Starting YouTube Clone E2E tests...")
    
    # Test 1: Health check
    if not test_health_check():
        print("E2E tests failed: API not healthy")
        return False
    
    # Test 2: User registration
    access_token, refresh_token = test_user_registration()
    if not access_token:
        print("E2E tests failed: User registration failed")
        return False
    
    # Test 3: Create channel
    if not test_create_channel(access_token):
        print("E2E tests failed: Channel creation failed")
        return False
    
    # Test 4: Create upload session
    video_id = test_create_upload_session(access_token)
    if not video_id:
        print("E2E tests failed: Upload session creation failed")
        return False
    
    # Test 5: List videos
    if not test_list_videos():
        print("E2E tests failed: Video listing failed")
        return False
    
    print("All E2E tests passed! 🎉")
    return True

if __name__ == '__main__':
    success = main()
    exit(0 if success else 1)