#!/usr/bin/env python3
"""
Simple runner script for the Flask Typing Pattern Analyzer
"""
from app import app, init_db
import os

if __name__ == '__main__':
    print("🚀 Starting Flask Typing Pattern Analyzer...")
    print("📊 Initializing database...")
    init_db()
    
    port = int(os.environ.get('PORT', 5000))
    debug = os.environ.get('FLASK_ENV') == 'development'
    
    print(f"🌐 Server will run on http://localhost:{port}")
    print("📝 Open your browser and start typing to analyze your patterns!")
    
    app.run(host='0.0.0.0', port=port, debug=debug)