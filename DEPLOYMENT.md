# Deployment Guide

## Local Development

1. **Setup Environment**:
   ```bash
   cd p3
   pip install -r requirements.txt
   ```

2. **Generate Demo Data** (optional):
   ```bash
   python demo_data.py
   ```

3. **Run Application**:
   ```bash
   python run.py
   ```
   Or directly:
   ```bash
   python app.py
   ```

4. **Access**: http://localhost:5000

## Heroku Deployment

1. **Install Heroku CLI** and login:
   ```bash
   heroku login
   ```

2. **Create Heroku App**:
   ```bash
   heroku create your-typing-analyzer
   ```

3. **Deploy**:
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git push heroku main
   ```

4. **Open App**:
   ```bash
   heroku open
   ```

## Vercel Deployment

1. **Install Vercel CLI**:
   ```bash
   npm i -g vercel
   ```

2. **Create vercel.json**:
   ```json
   {
     "version": 2,
     "builds": [
       {
         "src": "./app.py",
         "use": "@vercel/python"
       }
     ],
     "routes": [
       {
         "src": "/(.*)",
         "dest": "/"
       }
     ]
   }
   ```

3. **Deploy**:
   ```bash
   vercel --prod
   ```

## Testing

1. **Run Test Script**:
   ```bash
   python test_app.py
   ```

2. **Manual Testing**:
   - Type in the textarea
   - Click "Analyze" 
   - Check radar chart appears
   - Visit /history page
   - Try CSV export
   - Test daily challenge

## Features Checklist

- ✅ Real-time keystroke tracking
- ✅ Heuristic mood analysis
- ✅ Interactive radar charts
- ✅ SQLite session storage
- ✅ CSV export functionality
- ✅ Daily typing challenges
- ✅ Responsive design
- ✅ Session history

## Demo Video Script

1. **Introduction** (10s):
   "This is a Flask typing pattern analyzer that uses heuristics to determine your typing mood."

2. **Typing Demo** (30s):
   - Type sample text with various patterns
   - Show different typing speeds
   - Include corrections/backspaces

3. **Analysis Results** (30s):
   - Click analyze button
   - Show radar chart
   - Explain mood categories
   - Show metrics breakdown

4. **Features Tour** (20s):
   - Visit history page
   - Show CSV export
   - Demonstrate daily challenge

Total: 90 seconds