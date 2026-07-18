# ContentPulse - Quick Startup Guide

## Prerequisites
- Python 3.9+
- Node.js 18+
- Anthropic API Key (from https://console.anthropic.com)

## Step 1: Clone and Navigate

```bash
cd ContentPulse
```

## Step 2: Setup Environment

```bash
cp .env.example .env
```

Edit `.env` and add your Anthropic API key:
```
ANTHROPIC_API_KEY=sk-ant-xxxxxxxxxxxx
```

## Step 3: Start Backend

**Terminal 1:**
```bash
pip install -r requirements.txt

python -m uvicorn backend.app:app --reload --host 127.0.0.1 --port 8000
```

You should see:
```
Uvicorn running on http://127.0.0.1:8000
```

Verify API is working:
```bash
curl http://127.0.0.1:8000/health
```

## Step 4: Start Frontend

**Terminal 2:**
```bash
cd frontend
npm install
npm run dev
```

You should see:
```
  VITE v5.0.0 ready in 300 ms

  ➜  Local:   http://127.0.0.1:5173/
```

## Step 5: Open Application

Go to: **http://127.0.0.1:5173**

## What to Try

1. **Dashboard** (Home page)
   - See key metrics, top/bottom performers
   - View segmented analysis

2. **Report** 
   - Click "Generate Report"
   - View comprehensive editorial strategy
   - Export to JSON or HTML

3. **Chat**
   - Ask "What are the best performing tutorials?"
   - Get AI-powered insights with evidence

4. **Agent**
   - Click "Run Agent"
   - Watch the 5-phase workflow execute
   - See final recommendations and confidence score

## API Endpoints (for testing)

Dashboard:
```bash
curl http://127.0.0.1:8000/dashboard
```

Run Agent:
```bash
curl -X POST http://127.0.0.1:8000/agent/run
```

Chat:
```bash
curl -X POST http://127.0.0.1:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"question": "What topics are trending?"}'
```

API Documentation:
```
http://127.0.0.1:8000/docs
```

## Troubleshooting

**Backend won't start:**
- Check Python version: `python --version`
- Verify dependencies: `pip install -r requirements.txt`
- Check ANTHROPIC_API_KEY in .env

**Frontend won't start:**
- Check Node version: `node --version`
- Clear cache: `rm -rf node_modules package-lock.json`
- Reinstall: `npm install`

**API connection error:**
- Ensure backend is running on http://127.0.0.1:8000
- Check CORS settings in backend/app.py
- Check browser console for errors

**Claude service not working:**
- Verify ANTHROPIC_API_KEY is set correctly
- Try fallback mode (system will use deterministic reasoning)

## Next Steps

- Explore the code in `backend/services/` to understand the agent logic
- Modify the dataset in `data/content_dataset.csv` or regenerate it
- Customize the frontend components in `frontend/src/`
- Read the full README.md for architecture details
