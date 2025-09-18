#!/usr/bin/env python
"""
Verification script to check that all required files have been created.
"""
import os
import sys

# List of required files and directories (without Docker files)
REQUIRED_PATHS = [
    # Root directory files
    'README.md',
    '.gitignore',
    '.env.example',
    'Makefile',
    'SUMMARY.md',
    
    # Backend files
    'backend/app.py',
    'backend/config.py',
    'backend/requirements.txt',
    'backend/requirements-dev.txt',
    'backend/init_db.py',
    'backend/run_tests.py',
    'backend/__init__.py',
    
    # Backend app modules
    'backend/app/__init__.py',
    'backend/app/models.py',
    'backend/app/auth/__init__.py',
    'backend/app/auth/routes.py',
    'backend/app/videos/__init__.py',
    'backend/app/videos/routes.py',
    'backend/app/users/__init__.py',
    'backend/app/users/routes.py',
    'backend/app/admin/__init__.py',
    'backend/app/admin/routes.py',
    
    # Backend migrations
    'backend/migrations/alembic.ini',
    
    # Backend tests
    'backend/tests/conftest.py',
    'backend/tests/test_auth.py',
    'backend/tests/test_videos.py',
    
    # Backend docs
    'backend/docs/api.md',
    
    # Worker files
    'worker/requirements.txt',
    'worker/worker.py',
    
    # Frontend files
    'frontend/package.json',
    
    # Documentation
    'docs/architecture.md',
    'docs/deployment.md',
    'docs/development.md',
    'docs/video-processing.md',
    
    # Scripts
    'scripts/startup.sh',
    'scripts/status.sh',
    'scripts/e2e_test.py',
    'scripts/load_test.py',
    'scripts/verify_setup.py',
    'scripts/setup_local.sh',
]

def verify_paths():
    """Verify that all required paths exist."""
    base_path = '/Users/apple/Documents/projects/Youtube'
    missing_paths = []
    existing_paths = []
    
    print("Verifying YouTube Clone project structure...")
    print("=" * 50)
    
    for path in REQUIRED_PATHS:
        full_path = os.path.join(base_path, path)
        if os.path.exists(full_path):
            existing_paths.append(path)
            print(f"✓ {path}")
        else:
            missing_paths.append(path)
            print(f"✗ {path}")
    
    print("=" * 50)
    print(f"Total required paths: {len(REQUIRED_PATHS)}")
    print(f"Existing paths: {len(existing_paths)}")
    print(f"Missing paths: {len(missing_paths)}")
    
    if missing_paths:
        print("\nMissing paths:")
        for path in missing_paths:
            print(f"  - {path}")
        return False
    else:
        print("\n✓ All required paths exist!")
        return True

def main():
    """Main verification function."""
    success = verify_paths()
    return 0 if success else 1

if __name__ == '__main__':
    sys.exit(main())