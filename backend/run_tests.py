#!/usr/bin/env python
"""
Test runner script for the YouTube Clone backend.
"""
import subprocess
import sys
import os

def run_tests():
    """Run all tests with pytest."""
    try:
        # Run pytest with coverage
        result = subprocess.run([
            'pytest',
            '-v',
            '--tb=short',
            '--cov=app',
            '--cov-report=term-missing',
            '--cov-report=html:htmlcov',
            'tests/'
        ], cwd=os.path.dirname(os.path.abspath(__file__)))
        
        return result.returncode
    except FileNotFoundError:
        print("Error: pytest not found. Please install it with 'pip install pytest pytest-cov'")
        return 1

if __name__ == '__main__':
    exit_code = run_tests()
    sys.exit(exit_code)