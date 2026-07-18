# ContentPulse Quick Start Guide

## ⚡ Get Started in 5 Minutes

### Prerequisites
- Python 3.10+
- Node.js 18+ (for frontend)
- Anthropic API key (get from https://console.anthropic.com/api_keys)

### 1. Backend Setup (2 min)

```bash
cd ContentPulse

# Install dependencies
pip install -r requirements.txt

# Create .env file with your API key
echo "ANTHROPIC_API_KEY=your-key-here" > .env

# Start the server
python -m uvicorn backend.app:app --reload
```

✅ Backend running on `http://127.0.0.1:8000`

### 2. Frontend Setup (3 min)

```bash
cd ContentPulse/frontend

# Install dependencies
npm install

# Build for production OR start dev server
npm run build      # For production
npm run dev        # For development (runs on http://127.0.0.1:5173)
```

✅ Frontend ready

---

## 🧪 Test the API

```bash
# 1. Health check
curl http://127.0.0.1:8000/health

# 2. Get dashboard
curl http://127.0.0.1:8000/dashboard

# 3. Get segments
curl http://127.0.0.1:8000/segments

# 4. Generate report
curl -X POST http://127.0.0.1:8000/report \
  -H "Content-Type: application/json" \
  -d '{}'

# 5. Ask a question
curl -X POST http://127.0.0.1:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"question": "What content is working best?"}'
```

---

## 🔧 Troubleshooting

| Problem | Solution |
|---------|----------|
| "ANTHROPIC_API_KEY not set" | Create `.env` with your API key |
| "Port 8000 already in use" | Kill process: `lsof -i :8000 \| grep LISTEN \| awk '{print $2}' \| xargs kill -9` |
| "ModuleNotFoundError" | Run `pip install -r requirements.txt` again |
| "Chat endpoint fails" | Check logs - fallback mode will still return an answer |

---

## 📚 Full Documentation

- **MANUAL_TEST.md** - Complete testing guide with all endpoints
- **PRODUCTION_READINESS_CHECKLIST.md** - Validation matrix
- **FINAL_SUMMARY.md** - Architecture and features overview
- **STARTUP.md** - Detailed setup instructions

---

## 🚀 Demo Talking Points

1. **Observe** - AI parses your question
2. **Analyze** - Searches dataset for relevant articles
3. **Reason** - Claude synthesizes insights with evidence
4. **Act** - Returns actionable recommendations

**Live Demo:**
```bash
# Ask questions like:
curl -X POST http://127.0.0.1:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"question": "What are the best performing tutorials for AI?"}'
```

---

## 📊 What You Get

| Endpoint | What It Does |
|----------|--------------|
| GET /health | Health status |
| GET /dashboard | Content analytics overview |
| GET /segments | Breakdown by topic/format/audience/channel |
| POST /report | Strategic recommendations |
| POST /chat | Q&A with AI reasoning |

All responses include evidence, metrics, and recommendations.

---

## 🎯 Key Features

✅ **RAG-Powered** - Answers grounded in real data
✅ **Fallback Mode** - Works without Claude API key
✅ **Production Ready** - Comprehensive error handling
✅ **Fully Documented** - Complete testing & deployment guides
✅ **No Dependencies Needed** - All included in requirements.txt

---

**Status:** ✅ Production Ready
**Last Updated:** January 2024
