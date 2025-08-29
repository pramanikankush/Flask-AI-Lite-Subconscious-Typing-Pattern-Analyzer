#!/usr/bin/env python3
"""
Quick test script to verify Flask app functionality
"""
import requests
import json

def test_app():
    base_url = "http://localhost:5000"
    
    # Test data
    test_keystrokes = [
        {"type": "keydown", "key": "h", "timestamp": 1000},
        {"type": "keyup", "key": "h", "timestamp": 1100},
        {"type": "keydown", "key": "e", "timestamp": 1200},
        {"type": "keyup", "key": "e", "timestamp": 1300},
        {"type": "keydown", "key": "l", "timestamp": 1400},
        {"type": "keyup", "key": "l", "timestamp": 1500},
        {"type": "keydown", "key": "l", "timestamp": 1600},
        {"type": "keyup", "key": "l", "timestamp": 1700},
        {"type": "keydown", "key": "o", "timestamp": 1800},
        {"type": "keyup", "key": "o", "timestamp": 1900},
        {"type": "keydown", "key": "Backspace", "timestamp": 2000},
        {"type": "keyup", "key": "Backspace", "timestamp": 2100},
    ]
    
    test_data = {
        "text": "hello",
        "keystrokes": test_keystrokes
    }
    
    try:
        # Test analyze endpoint
        response = requests.post(f"{base_url}/analyze", 
                               json=test_data,
                               headers={'Content-Type': 'application/json'})
        
        if response.status_code == 200:
            result = response.json()
            print("✅ Analysis successful!")
            print(f"Mood: {result['mood']}")
            print(f"Confidence: {result['confidence']}")
            print(f"Focus: {result['focus']}")
            print(f"Stress: {result['stress']}")
        else:
            print(f"❌ Analysis failed: {response.status_code}")
            
        # Test challenge endpoint
        response = requests.get(f"{base_url}/challenge")
        if response.status_code == 200:
            challenge = response.json()
            print(f"✅ Challenge: {challenge['challenge']}")
        else:
            print(f"❌ Challenge failed: {response.status_code}")
            
    except requests.exceptions.ConnectionError:
        print("❌ Cannot connect to Flask app. Make sure it's running on localhost:5000")
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    print("Testing Flask Typing Pattern Analyzer...")
    test_app()