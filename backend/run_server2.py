#!/usr/bin/env python
"""
Simple script to run the Flask server.
"""

if __name__ == '__main__':
    # Import and run the application
    from application import app
    app.run(host='0.0.0.0', port=5004, debug=True)
