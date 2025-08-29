# Flask AI-Lite — Subconscious Typing Pattern Analyzer

A Flask web application that analyzes typing patterns to provide insights about focus, stress, and confidence levels through heuristic analysis.

## Features

- **Real-time Keystroke Tracking**: Captures typing speed, pauses, corrections, and burst patterns
- **Mood Analysis**: Uses heuristic rules to determine typing mood (Confident & Focused, Stressed, Distracted, etc.)
- **Visual Analytics**: Interactive radar chart showing confidence, focus, and stress levels
- **Session History**: Stores past sessions with SQLite database
- **CSV Export**: Download typing history for further analysis
- **Daily Challenges**: Personalized typing exercises based on patterns

## Setup Instructions

1. **Clone and Navigate**:
   ```bash
   cd p3
   ```

2. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Run Application**:
   ```bash
   python app.py
   ```

4. **Access**: Open http://localhost:5000 in your browser

## Heuristic Logic Rules

### Confidence Score (0-100)
- Base: 50 points
- +2 points per WPM above 40
- -5 points per backspace
- +10 points per typing burst

### Focus Score (0-100)
- Base: 70 points
- -2 points per pause >500ms
- -3 points per backspace

### Stress Score (0-100)
- Base: 0 points
- +8 points per backspace
- +3 points per long pause
- -5 points per typing burst

### Mood Categories
- **Confident & Focused**: Confidence >70 AND Focus >60
- **Stressed**: Stress >60
- **Distracted**: Focus <40
- **Hesitant**: Confidence <30
- **Balanced**: Default state

## Technical Stack

- **Backend**: Flask (Python)
- **Database**: SQLite
- **Frontend**: Tailwind CSS, Vanilla JavaScript
- **Charts**: Chart.js (Radar charts)
- **Tracking**: KeyDown/KeyUp event listeners

## File Structure

```
p3/
├── app.py              # Main Flask application
├── requirements.txt    # Python dependencies
├── typing_data.db     # SQLite database (auto-created)
├── templates/
│   ├── base.html      # Base template
│   ├── index.html     # Main typing interface
│   └── history.html   # Session history page
└── README.md          # This file
```

## API Endpoints

- `GET /` - Main typing interface
- `POST /analyze` - Analyze typing pattern
- `GET /history` - View session history
- `GET /export` - Download CSV export
- `GET /challenge` - Get daily typing challenge

## Demo Flow

1. User types text in the textarea
2. JavaScript captures all keystrokes with timestamps
3. Click "Analyze" sends data to Flask backend
4. Heuristic analysis calculates mood metrics
5. Results displayed with radar chart and mood report
6. Session saved to SQLite database
7. History page shows past sessions with export option