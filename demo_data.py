#!/usr/bin/env python3
"""
Demo data generator for testing the typing pattern analyzer
"""
import sqlite3
import json
from datetime import datetime, timedelta
import random

def generate_demo_sessions():
    """Generate sample typing sessions for demonstration"""
    
    demo_sessions = [
        {
            'text': 'The quick brown fox jumps over the lazy dog.',
            'avg_speed': 65.2,
            'pauses': 2,
            'avg_pause': 800,
            'backspaces': 1,
            'bursts': 3,
            'mood': 'Confident & Focused'
        },
        {
            'text': 'This is a test of my typing skills under pressure.',
            'avg_speed': 42.1,
            'pauses': 8,
            'avg_pause': 1200,
            'backspaces': 7,
            'bursts': 0,
            'mood': 'Stressed'
        },
        {
            'text': 'I am trying to type but keep getting distracted.',
            'avg_speed': 38.5,
            'pauses': 12,
            'avg_pause': 2000,
            'backspaces': 4,
            'bursts': 1,
            'mood': 'Distracted'
        },
        {
            'text': 'Not sure what to write here...',
            'avg_speed': 25.3,
            'pauses': 5,
            'avg_pause': 1500,
            'backspaces': 8,
            'bursts': 0,
            'mood': 'Hesitant'
        },
        {
            'text': 'This feels like a normal typing session.',
            'avg_speed': 52.7,
            'pauses': 4,
            'avg_pause': 600,
            'backspaces': 2,
            'bursts': 2,
            'mood': 'Balanced'
        }
    ]
    
    conn = sqlite3.connect('typing_data.db')
    c = conn.cursor()
    
    # Create table if not exists
    c.execute('''CREATE TABLE IF NOT EXISTS sessions
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  timestamp TEXT,
                  text_typed TEXT,
                  avg_speed REAL,
                  total_pauses INTEGER,
                  avg_pause_duration REAL,
                  backspaces INTEGER,
                  burst_count INTEGER,
                  mood_score TEXT,
                  raw_data TEXT)''')
    
    # Insert demo data
    for i, session in enumerate(demo_sessions):
        timestamp = (datetime.now() - timedelta(days=i)).isoformat()
        raw_data = json.dumps({'demo': True, 'session_id': i})
        
        c.execute('''INSERT INTO sessions 
                     (timestamp, text_typed, avg_speed, total_pauses, avg_pause_duration, 
                      backspaces, burst_count, mood_score, raw_data)
                     VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)''',
                  (timestamp, session['text'], session['avg_speed'],
                   session['pauses'], session['avg_pause'], session['backspaces'],
                   session['bursts'], session['mood'], raw_data))
    
    conn.commit()
    conn.close()
    
    print(f"Generated {len(demo_sessions)} demo sessions")

if __name__ == '__main__':
    print("Generating demo data for Typing Pattern Analyzer...")
    generate_demo_sessions()
    print("Demo data ready! Run the app and check /history")