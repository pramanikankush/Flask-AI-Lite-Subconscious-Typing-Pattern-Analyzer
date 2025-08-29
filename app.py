from flask import Flask, render_template, request, jsonify, send_file
import sqlite3
import json
import csv
import io
from datetime import datetime
import os

app = Flask(__name__)

# Initialize database
def init_db():
    conn = sqlite3.connect('typing_data.db')
    c = conn.cursor()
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
    conn.commit()
    conn.close()

# Heuristic analysis function
def analyze_typing_pattern(data):
    try:
        keystrokes = data.get('keystrokes', [])
        text = data.get('text', '')
        
        if not keystrokes or len(keystrokes) < 2:
            return {
                'mood': 'Insufficient Data',
                'confidence': 50,
                'focus': 50,
                'stress': 0,
                'avg_speed': 0,
                'pauses': 0,
                'avg_pause': 0,
                'backspaces': 0,
                'bursts': 0
            }
        
        # Calculate metrics
        total_time = keystrokes[-1]['timestamp'] - keystrokes[0]['timestamp']
        
        # Count actual keydown events for characters
        char_keydowns = [k for k in keystrokes if k['type'] == 'keydown' and len(k.get('key', '')) == 1]
        words = len(text.split()) if text else len(char_keydowns) / 5  # Estimate words
        
        avg_speed = (words / (total_time / 1000 / 60)) if total_time > 0 else 0
        
        # Find pauses (gaps > 500ms between keystrokes)
        pauses = []
        for i in range(1, len(keystrokes)):
            time_diff = keystrokes[i]['timestamp'] - keystrokes[i-1]['timestamp']
            if time_diff > 500:
                pauses.append(time_diff)
        
        backspaces = len([k for k in keystrokes if k.get('key') == 'Backspace'])
        
        # Burst detection (fast consecutive typing)
        bursts = 0
        consecutive_fast = 0
        for i in range(1, len(keystrokes)):
            time_diff = keystrokes[i]['timestamp'] - keystrokes[i-1]['timestamp']
            if time_diff < 200 and keystrokes[i]['type'] == 'keydown':
                consecutive_fast += 1
            else:
                if consecutive_fast >= 3:
                    bursts += 1
                consecutive_fast = 0
        
        # Heuristic rules
        confidence = max(0, min(100, 50 + (avg_speed - 40) * 2 - backspaces * 5 + bursts * 10))
        focus = max(0, min(100, 70 - len(pauses) * 2 - backspaces * 3))
        stress = max(0, min(100, backspaces * 8 + len(pauses) * 3 - bursts * 5))
        
        # Determine mood
        if confidence > 70 and focus > 60:
            mood = "Confident & Focused"
        elif stress > 60:
            mood = "Stressed"
        elif focus < 40:
            mood = "Distracted"
        elif confidence < 30:
            mood = "Hesitant"
        else:
            mood = "Balanced"
        
        return {
            'mood': mood,
            'confidence': round(confidence),
            'focus': round(focus),
            'stress': round(stress),
            'avg_speed': round(avg_speed, 1),
            'pauses': len(pauses),
            'avg_pause': round(sum(pauses) / len(pauses) if pauses else 0, 1),
            'backspaces': backspaces,
            'bursts': bursts
        }
    except Exception as e:
        print(f"Error in analyze_typing_pattern: {str(e)}")
        return {
            'mood': 'Error',
            'confidence': 0,
            'focus': 0,
            'stress': 0,
            'avg_speed': 0,
            'pauses': 0,
            'avg_pause': 0,
            'backspaces': 0,
            'bursts': 0
        }

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/analyze', methods=['POST'])
def analyze():
    try:
        data = request.json
        if not data:
            return jsonify({'error': 'No data received'}), 400
        
        print(f"Received data: {data}")  # Debug log
        
        analysis = analyze_typing_pattern(data)
        print(f"Analysis result: {analysis}")  # Debug log
        
        # Save to database
        conn = sqlite3.connect('typing_data.db')
        c = conn.cursor()
        c.execute('''INSERT INTO sessions 
                     (timestamp, text_typed, avg_speed, total_pauses, avg_pause_duration, 
                      backspaces, burst_count, mood_score, raw_data)
                     VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)''',
                  (datetime.now().isoformat(), data.get('text', ''), analysis['avg_speed'],
                   analysis['pauses'], analysis['avg_pause'], analysis['backspaces'],
                   analysis['bursts'], analysis['mood'], json.dumps(data)))
        conn.commit()
        conn.close()
        
        return jsonify(analysis)
    except Exception as e:
        print(f"Error in analyze: {str(e)}")  # Debug log
        return jsonify({'error': str(e)}), 500

@app.route('/history')
def history():
    conn = sqlite3.connect('typing_data.db')
    c = conn.cursor()
    c.execute('SELECT * FROM sessions ORDER BY timestamp DESC LIMIT 10')
    sessions = c.fetchall()
    conn.close()
    
    return render_template('history.html', sessions=sessions)

@app.route('/export')
def export():
    conn = sqlite3.connect('typing_data.db')
    c = conn.cursor()
    c.execute('SELECT timestamp, avg_speed, total_pauses, backspaces, mood_score FROM sessions')
    data = c.fetchall()
    conn.close()
    
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(['Timestamp', 'Avg Speed (WPM)', 'Pauses', 'Backspaces', 'Mood'])
    writer.writerows(data)
    
    mem = io.BytesIO()
    mem.write(output.getvalue().encode('utf-8'))
    mem.seek(0)
    
    return send_file(mem, as_attachment=True, download_name='typing_history.csv', mimetype='text/csv')

@app.route('/challenge')
def challenge():
    # Simple daily challenge suggestions
    challenges = [
        "Type this sentence as fast as possible: 'The quick brown fox jumps over the lazy dog.'",
        "Practice typing numbers: 1234567890 (repeat 5 times)",
        "Focus on accuracy: Type slowly and avoid any backspaces for 2 minutes",
        "Speed burst: Type as fast as you can for 30 seconds",
        "Mindful typing: Take a deep breath between each word"
    ]
    import random
    daily_challenge = random.choice(challenges)
    return jsonify({'challenge': daily_challenge})

if __name__ == '__main__':
    init_db()
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=True)