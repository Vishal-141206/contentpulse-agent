# ContentPulse Manual Testing Guide

Complete step-by-step guide for setting up and testing the ContentPulse Autonomous Editorial Intelligence Agent.

---

## Prerequisites

- **Python 3.10 or higher** (check with `python --version`)
- **Git** (for cloning, if needed)
- **curl** or Postman (for API testing)
- An **Anthropic API key** (for Claude integration)

---

## Setup Instructions

### 1. Install Python Dependencies

From the `ContentPulse` root directory:

```bash
pip install -r requirements.txt
```

**Expected output:** All packages installed successfully (no errors).

**Dependencies installed:**
- FastAPI (web framework)
- Uvicorn (ASGI server)
- Pydantic (data validation)
- Anthropic (Claude API client)
- pandas (data analysis)
- python-dotenv (environment configuration)

### 2. Create `.env` Configuration File

Create a `.env` file in the `ContentPulse` root directory:

```bash
# Create .env file
touch .env  # On macOS/Linux
# Or use your editor to create it on Windows
```

Add the following content:

```env
# Anthropic API Configuration
ANTHROPIC_API_KEY=your-actual-api-key-here

# Application Settings (optional)
ENVIRONMENT=development
DEBUG=true
LOG_LEVEL=INFO
API_HOST=127.0.0.1
API_PORT=8000
```

**Important:** 
- Replace `your-actual-api-key-here` with your actual Anthropic API key
- Get your key from: https://console.anthropic.com/api_keys
- The key should start with `sk-ant-`
- Never commit `.env` to version control (it's in `.gitignore`)

### 3. Verify Dataset

The dataset should be present at `data/content_dataset.csv`. Check it exists:

```bash
# List the data directory
ls -la data/  # macOS/Linux
dir data     # Windows PowerShell
```

**Expected:** `content_dataset.csv` file with ~100 rows of content performance data.

### 4. Start the Backend API Server

From the `ContentPulse` root directory, start the Uvicorn server:

```bash
python -m uvicorn backend.app:app --reload --host 127.0.0.1 --port 8000
```

**Expected output:**
```
INFO:     Uvicorn running on http://127.0.0.1:8000
INFO:     Application startup complete
```

The server is now ready to accept requests. Keep this terminal open.

---

## API Endpoint Testing

In a **new terminal window**, test each endpoint:

### 1. Health Check

**Endpoint:** `GET /health`

```bash
curl -X GET http://127.0.0.1:8000/health
```

**Expected Response:**
```json
{
  "status": "healthy",
  "timestamp": "2024-01-15T10:30:45.123456"
}
```

**Status Code:** `200 OK`

---

### 2. Dashboard Overview

**Endpoint:** `GET /dashboard`

```bash
curl -X GET http://127.0.0.1:8000/dashboard
```

**Expected Response:**
```json
{
  "timestamp": "2024-01-15T10:30:45.123456",
  "dashboard": {
    "total_articles": 100,
    "total_views": 1250000,
    "avg_engagement_rate": 0.045,
    "total_conversions": 5000,
    "top_performing_topics": ["AI", "Data Science"],
    "top_performing_formats": ["Tutorial", "Case Study"],
    "channels": {
      "Blog": { "articles": 30, "total_views": 450000 },
      "LinkedIn": { "articles": 25, "total_views": 300000 },
      "Newsletter": { "articles": 25, "total_views": 350000 },
      "YouTube": { "articles": 20, "total_views": 150000 }
    },
    "key_metrics": {
      "avg_views_per_article": 12500,
      "conversion_rate": 0.004,
      "avg_search_rank": 8
    }
  }
}
```

**Status Code:** `200 OK`

---

### 3. Content Segments Analysis

**Endpoint:** `GET /segments`

```bash
curl -X GET http://127.0.0.1:8000/segments
```

**Expected Response:**
```json
{
  "timestamp": "2024-01-15T10:30:45.123456",
  "segments": {
    "by_topic": {
      "AI": {
        "article_count": 25,
        "avg_engagement_rate": 0.052,
        "avg_views": 15000,
        "avg_conversions": 60
      },
      "Data Science": {
        "article_count": 22,
        "avg_engagement_rate": 0.048,
        "avg_views": 14500,
        "avg_conversions": 58
      }
    },
    "by_format": {
      "Tutorial": {
        "article_count": 30,
        "avg_engagement_rate": 0.055,
        "avg_views": 16000,
        "avg_conversions": 65
      }
    },
    "by_audience": {
      "Beginner": {
        "article_count": 35,
        "avg_engagement_rate": 0.042,
        "avg_views": 11000,
        "avg_conversions": 44
      }
    },
    "by_channel": {
      "Blog": {
        "article_count": 30,
        "avg_engagement_rate": 0.041,
        "avg_views": 15000,
        "avg_conversions": 60
      }
    }
  }
}
```

**Status Code:** `200 OK`

---

### 4. Generate Editorial Report

**Endpoint:** `POST /report`

```bash
curl -X POST http://127.0.0.1:8000/report \
  -H "Content-Type: application/json" \
  -d '{}'
```

**Expected Response:**
```json
{
  "timestamp": "2024-01-15T10:30:45.123456",
  "report": {
    "title": "ContentPulse Editorial Strategy Report",
    "generated_at": "2024-01-15T10:30:45.123456",
    "executive_summary": "Content performance analysis across all metrics...",
    "key_findings": [
      "AI and Data Science topics show highest engagement",
      "Tutorial format consistently outperforms other formats",
      "Beginner audience segment has highest volume but lower engagement"
    ],
    "recommendations": [
      "Increase AI content production to 30% of output",
      "Focus on tutorial format for technical topics",
      "Develop more intermediate/advanced content for engagement"
    ],
    "performance_trends": {
      "top_topics": ["AI", "Data Science", "Marketing"],
      "top_formats": ["Tutorial", "Case Study"],
      "top_channels": ["Blog", "Newsletter"]
    },
    "next_actions": [
      "Commission 5-10 intermediate AI tutorials",
      "Test case study format with Data Science audience",
      "Analyze Newsletter performance in detail"
    ]
  }
}
```

**Status Code:** `200 OK`

---

### 5. Chat / Q&A with Evidence

**Endpoint:** `POST /chat`

```bash
# Example 1: Best performing tutorials for AI
curl -X POST http://127.0.0.1:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"question": "What content is working best?"}'
```

**Expected Response:**
```json
{
  "timestamp": "2024-01-15T10:30:45.123456",
  "chat": {
    "question": "What content is working best?",
    "answer": "Based on our analysis, AI tutorials are performing exceptionally well with over 15,000 average views and 5.2% engagement rate. Tutorial format across all topics shows the highest performance metrics...",
    "confidence": 0.85,
    "key_insights": [
      "AI content leads with 15k+ views per article",
      "Tutorials have 5.5% average engagement",
      "Blog channel drives 36% of total views"
    ],
    "recommendations": [
      "Scale AI tutorial production",
      "Expand tutorial format to other high-engagement topics",
      "Leverage Blog channel for SEO benefits"
    ],
    "is_claude_generated": true,
    "evidence": {
      "articles_found": 5,
      "segment_stats": {
        "article_count": 5,
        "avg_views": 15000,
        "avg_engagement": 0.052,
        "total_conversions": 300
      },
      "trends": {
        "views_trend": "up",
        "views_change_pct": 12.5,
        "engagement_trend": "up",
        "engagement_change_pct": 8.3
      }
    }
  }
}
```

**Status Code:** `200 OK`

#### Additional Chat Examples:

**Example 2: Best performing tutorials for AI:**
```bash
curl -X POST http://127.0.0.1:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"question": "What are the best performing tutorials for AI?"}'
```

**Example 3: Beginner content performance:**
```bash
curl -X POST http://127.0.0.1:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"question": "How is our beginner content performing?"}'
```

**Example 4: Trending topics:**
```bash
curl -X POST http://127.0.0.1:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"question": "What topics are emerging with growth?"}'
```

**Example 5: Channel comparison:**
```bash
curl -X POST http://127.0.0.1:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"question": "Compare blog vs LinkedIn performance"}'
```

---

## Fallback Mode Testing (No Valid API Key)

If the `ANTHROPIC_API_KEY` is invalid or missing, the chat endpoint will automatically fall back to grounded analysis:

```bash
# Test with an invalid API key
# Set ANTHROPIC_API_KEY=invalid in .env

curl -X POST http://127.0.0.1:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"question": "What content is working best?"}'
```

**Expected Response (Fallback Mode):**
```json
{
  "timestamp": "2024-01-15T10:30:45.123456",
  "chat": {
    "question": "What content is working best?",
    "answer": "Based on dataset analysis, the top performing content is 'Advanced AI Techniques' with 18,500 views and 5.8% engagement...",
    "confidence": 0.65,
    "key_insights": [
      "Best article: Advanced AI Techniques (18,500 views)",
      "Average engagement: 4.8%",
      "Total conversions: 480"
    ],
    "recommendations": [
      "Scale up distribution for high-engagement content segments",
      "Review content strategy based on your performance metrics"
    ],
    "is_claude_generated": false,
    "evidence": { ... }
  }
}
```

**Notice:**
- `confidence` is lower (0.65 vs 0.85)
- `is_claude_generated` is `false`
- Answer is based purely on dataset analysis
- Endpoint still returns `200 OK` (doesn't fail)

---

## Error Handling Tests

### Invalid Question (Too Short)

```bash
curl -X POST http://127.0.0.1:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"question": "ok"}'
```

**Expected Response:** `422 Unprocessable Entity`
```json
{
  "error": "Validation error",
  "detail": "Question must be between 5 and 500 characters"
}
```

### Invalid JSON

```bash
curl -X POST http://127.0.0.1:8000/chat \
  -H "Content-Type: application/json" \
  -d '{invalid json}'
```

**Expected Response:** `422 Unprocessable Entity`

### Missing Required Field

```bash
curl -X POST http://127.0.0.1:8000/chat \
  -H "Content-Type: application/json" \
  -d '{}'
```

**Expected Response:** `422 Unprocessable Entity`

### Port Already in Use

If you see: `Address already in use`

**Solution:**
```bash
# Find and kill the process using port 8000
# macOS/Linux:
lsof -i :8000
kill -9 <PID>

# Windows PowerShell:
netstat -ano | findstr :8000
taskkill /PID <PID> /F

# Or use a different port:
python -m uvicorn backend.app:app --reload --port 8001
```

---

## Troubleshooting

### Issue: "ANTHROPIC_API_KEY" not set

**Symptom:** Error message about missing API key during startup

**Solution:**
1. Create `.env` file in ContentPulse root
2. Add: `ANTHROPIC_API_KEY=your-key-here`
3. Restart the server

### Issue: "Dataset not found" error

**Symptom:** FileNotFoundError for `data/content_dataset.csv`

**Solution:**
1. Verify you're running from ContentPulse root directory
2. Check that `data/content_dataset.csv` exists
3. Verify file permissions

### Issue: Import errors (ModuleNotFoundError)

**Symptom:** `ModuleNotFoundError: No module named 'backend'`

**Solution:**
1. Ensure you're in the ContentPulse root directory
2. Run: `pip install -r requirements.txt` again
3. Check Python version: `python --version` (need 3.10+)

### Issue: 500 Internal Server Error

**Symptom:** API returns error 500

**Solution:**
1. Check server logs for the actual error
2. Verify dataset is not empty/corrupted
3. Ensure API key is valid (if using Claude)
4. Check file permissions on `data/` directory

### Issue: Claude API returns 401 Unauthorized

**Symptom:** Chat endpoint fails with authentication error

**Solution:**
1. Verify API key is correct: `echo $ANTHROPIC_API_KEY`
2. Check key format (should start with `sk-ant-`)
3. Verify key is not expired in Anthropic dashboard
4. Clear `.env` and reload: `source .env` (macOS/Linux)

---

## Performance Expectations

### Response Times

- **Health Check:** < 10ms
- **Dashboard:** 100-500ms
- **Segments:** 200-800ms
- **Report Generation:** 1-3 seconds
- **Chat (with Claude):** 3-8 seconds
- **Chat (fallback):** 200-500ms

### Dataset

- **Total Articles:** ~100
- **Avg Views per Article:** 12,500
- **Topics:** AI, SEO, Marketing, Product, Data Science, Career
- **Formats:** Tutorial, Listicle, Opinion, Video, Case Study
- **Audiences:** Beginner, Intermediate, Enterprise
- **Channels:** Blog, LinkedIn, Newsletter, YouTube

---

## Verification Checklist

After running all tests, verify:

- ✅ All 5 endpoints return 200 OK
- ✅ Health check responds instantly
- ✅ Dashboard shows all metrics
- ✅ Segments analysis breaks down by all dimensions
- ✅ Report generates with recommendations
- ✅ Chat answers questions with evidence
- ✅ Chat fallback works with invalid API key
- ✅ Error handling returns proper status codes
- ✅ Validation errors are user-friendly
- ✅ No hardcoded secrets in responses
- ✅ Server handles concurrent requests
- ✅ Logs are informative and helpful

---

## Next Steps

### Production Deployment

Before deploying to production:

1. Set `ENVIRONMENT=production` in `.env`
2. Set `DEBUG=false` in `.env`
3. Set `LOG_LEVEL=WARNING` in `.env`
4. Use environment variables instead of `.env` file
5. Deploy with a production ASGI server (Gunicorn)
6. Set up monitoring and alerting
7. Enable HTTPS/SSL
8. Use a reverse proxy (Nginx)

### Frontend Integration

The frontend (React) connects to this API:

```bash
cd frontend
npm install
npm run dev
```

Frontend runs on `http://localhost:5173` and connects to backend on `http://localhost:8000`

### Monitoring

Key endpoints to monitor in production:

- GET `/health` - Check server status every 30 seconds
- GET `/dashboard` - Monitor response time for performance regression
- POST `/chat` - Monitor API key failures and fallback usage

---

## Support

For issues:

1. Check this troubleshooting guide first
2. Review server logs: `tail -f logs/app.log`
3. Verify `.env` configuration
4. Check API key validity
5. Test with minimal curl requests first

---

**Last Updated:** January 2024
**ContentPulse Version:** 1.0.0
