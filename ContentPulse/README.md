# ContentPulse: Autonomous Editorial Intelligence Agent

ContentPulse is a complete AI Agent application that autonomously analyzes content performance and provides strategic editorial recommendations. It demonstrates a full Observe → Analyze → Reason → Plan → Act workflow powered by Claude AI.

## 🎯 Problem & Solution

**Problem**: Editorial teams lack real-time, AI-driven insights into content performance and struggle to identify which pieces to promote, refresh, or discontinue.

**Solution**: ContentPulse is an autonomous agent that:
1. **Observes** content performance across 60+ articles across multiple channels
2. **Analyzes** patterns deterministically (no hallucination)
3. **Reasons** about data using Claude AI to extract insights
4. **Plans** editorial actions (Continue, Stop, Refresh, Improve, Experiment, Create)
5. **Acts** by generating prioritized recommendations

## 🏗️ Architecture

```
ContentPulse AI Agent Workflow
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

┌─────────────────────────────────────────────────────────┐
│  OBSERVE: Load Dataset & Observations                   │
│  - 60 content pieces across 6 topics, 5 formats         │
│  - 4 channels, 3 audience segments                      │
└──────────────────┬──────────────────────────────────────┘
                   ↓
┌─────────────────────────────────────────────────────────┐
│  ANALYZE: Deterministic Analytics Engine                │
│  - Segment by topic, format, audience, channel          │
│  - Detect top/bottom performers, hidden gems            │
│  - Identify declining content, emerging topics          │
│  - Find search opportunities & content gaps             │
└──────────────────┬──────────────────────────────────────┘
                   ↓
┌─────────────────────────────────────────────────────────┐
│  REASON: Claude AI Reasoning                            │
│  - Receive aggregated metrics (NO raw data)             │
│  - Generate executive summary                           │
│  - Identify strategic opportunities                     │
│  - Ground reasoning in actual data                      │
└──────────────────┬──────────────────────────────────────┘
                   ↓
┌─────────────────────────────────────────────────────────┐
│  PLAN: Editorial Action Plan                            │
│  - Continue: Top performers (Priority 5)                │
│  - Stop: Poor performers (Priority 4)                   │
│  - Refresh: Declining content (Priority 4)              │
│  - Improve: Mediocre content (Priority 3)               │
│  - Experiment: New formats/topics (Priority 3)          │
│  - Create: New articles for gaps (Priority 3)           │
│  - Rank by business value                               │
└──────────────────┬──────────────────────────────────────┘
                   ↓
┌─────────────────────────────────────────────────────────┐
│  ACT: Recommendations & Reports                         │
│  - Prioritized action list with metrics                 │
│  - Editorial strategy report                            │
│  - Content opportunities analysis                       │
│  - Conversational Q&A interface                         │
└─────────────────────────────────────────────────────────┘
```

## 📁 Project Structure

```
ContentPulse/
├── backend/
│   ├── services/
│   │   ├── dataset_generator.py       # Generate 60 synthetic articles
│   │   ├── analysis_engine.py         # Deterministic analytics
│   │   ├── planning_engine.py         # Editorial action planning
│   │   ├── claude_service.py          # Claude AI integration
│   │   ├── chat_service.py            # RAG-based Q&A
│   │   └── report_generator.py        # Report generation
│   ├── routes/
│   │   ├── agent.py                   # /agent/run - Full workflow
│   │   ├── dashboard.py               # /dashboard - Overview metrics
│   │   ├── segments.py                # /segments - Breakdown by topic/format
│   │   ├── report.py                  # /report - Editorial strategy
│   │   └── chat.py                    # /chat - Conversational Q&A
│   ├── models/
│   │   └── schemas.py                 # Pydantic request/response models
│   ├── utils/
│   │   └── helpers.py                 # Helper functions & validators
│   ├── app.py                         # FastAPI application
│   └── requirements.txt               # Python dependencies
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   │   ├── Header.jsx             # Navigation header
│   │   │   ├── MetricsCard.jsx        # KPI cards
│   │   │   ├── PerformanceChart.jsx   # Charts (bar, line, pie)
│   │   │   ├── ContentTable.jsx       # Reusable data table
│   │   │   └── LoadingAnimation.jsx   # Loading states
│   │   ├── pages/
│   │   │   ├── Dashboard.jsx          # Main dashboard
│   │   │   ├── Report.jsx             # Editorial report
│   │   │   ├── Chat.jsx               # AI chat interface
│   │   │   └── AgentRun.jsx           # Workflow visualization
│   │   ├── hooks/
│   │   │   ├── useAnalysis.js         # Dashboard data hooks
│   │   │   ├── useChat.js             # Chat state management
│   │   │   └── useAgentRun.js         # Agent execution hooks
│   │   ├── services/
│   │   │   └── api.js                 # Axios instance & endpoints
│   │   ├── App.jsx                    # Main app with routing
│   │   ├── main.jsx                   # Entry point
│   │   └── index.css                  # Global styles
│   ├── public/
│   │   └── index.html                 # HTML template
│   ├── package.json                   # Node dependencies
│   ├── vite.config.js                 # Vite configuration
│   ├── tailwind.config.js             # TailwindCSS config
│   └── postcss.config.js              # PostCSS config
├── data/
│   └── content_dataset.csv            # Generated synthetic data
├── .env.example                       # Environment template
├── .gitignore                         # Git ignore rules
└── README.md                          # This file
```

## 🚀 Quick Start

### Prerequisites
- Python 3.9+
- Node.js 18+
- Anthropic API key

### 1. Backend Setup

```bash
cd ContentPulse

# Install Python dependencies
pip install -r requirements.txt

# Create environment file
cp .env.example .env
# Edit .env and add your ANTHROPIC_API_KEY

# The dataset is already generated in data/content_dataset.csv
# To regenerate: python backend/services/dataset_generator.py

# Start the FastAPI server
python -m uvicorn backend.app:app --reload --host 127.0.0.1 --port 8000
```

API will be available at: `http://localhost:8000`

### 2. Frontend Setup

```bash
cd frontend

# Install Node dependencies
npm install

# Start development server
npm run dev
```

Frontend will be available at: `http://localhost:5173`

## 📊 API Endpoints

### Agent Workflow
- **POST /agent/run** - Execute full AI agent workflow
  - Returns: observations, analysis, reasoning, action_plan, recommendations
  - Confidence score: 0-1

### Dashboard
- **GET /dashboard** - Overview with key metrics and top/bottom performers
  - Returns: KPIs, top 5 performers, bottom 5 performers, trending topics

### Segments
- **GET /segments** - Breakdown by topic, format, audience, channel
  - Returns: Segmented analytics with stats for each dimension

### Reports
- **POST /report** - Generate comprehensive editorial strategy report
  - Returns: Executive summary, highlights, risks, action plan
- **POST /report/export/json** - Export as JSON
- **POST /report/export/html** - Export as HTML

### Chat (RAG-based Q&A)
- **POST /chat** - Ask questions about content performance
  - Input: `{"question": "What are the best performing tutorials?"}`
  - Returns: Answer with supporting evidence and recommendations

## 🧠 How the AI Agent Works

### Step 1: OBSERVE
The agent loads the dataset and creates baseline observations:
- Total articles, channels, topics, formats, audience segments
- Date range of content

### Step 2: ANALYZE
Deterministic analytics engine processes data:
- Segments content by all dimensions
- Computes statistics (mean, median, percentiles, std dev)
- Identifies patterns:
  - Top 5 performers by engagement score
  - Bottom 5 underperformers
  - Hidden gems (high engagement, low visibility)
  - Declining content (>20% metric drop)
  - Emerging topics (>10% growth)
  - Search opportunities (good rank, low views)
  - Content gaps (missing combinations)

### Step 3: REASON
Claude AI analyzes aggregated metrics:
```python
# Claude receives ONLY:
{
    'total_articles': 60,
    'overall_statistics': {...},  # Aggregated only
    'topic_segments': {...},      # Count + stats, no raw rows
    'top_performers_count': 5,    # Count only
    'emerging_topics': ['AI', 'Data Science'],
    'search_opportunities_count': 6,
}

# Claude NEVER receives:
# - Raw article data
# - Individual metric values
# - Specific article IDs or titles in metrics
```

Claude returns:
- Executive summary of findings
- Strategic reasoning
- Identified opportunities
- High-level recommendations

### Step 4: PLAN
Planning engine converts analysis into actions:
- **CONTINUE**: Keep investing in top performers (Priority 5)
- **STOP**: Discontinue poor performers (Priority 4)
- **REFRESH**: Update declining content (Priority 4)
- **IMPROVE**: Enhance mediocre content (Priority 3)
- **EXPERIMENT**: Test new format/topic combos (Priority 3)
- **CREATE**: New articles for gaps (Priority 3)

Each action includes:
- Priority (1-5)
- Supporting metrics
- Business reasoning
- Expected impact
- Confidence score (0-1)

### Step 5: ACT
Generate final recommendations:
- Ranked by business value (views × engagement × conversions)
- Prioritized action list
- Editorial strategy report
- Content opportunity analysis

## 📈 Dataset Overview

The synthetic dataset includes 60 content pieces with realistic patterns:

**Topics**: AI, SEO, Marketing, Product, Data Science, Career
**Formats**: Tutorial, Listicle, Opinion, Video, Case Study
**Channels**: Blog, LinkedIn, Newsletter, YouTube
**Audiences**: Beginner, Intermediate, Enterprise

**Metrics per article**:
- Views, engagement_rate, avg_time_on_page, conversions, search_rank
- Previous period versions for trend detection
- Word count, duration (for format analysis)

**Built-in patterns**:
- ✅ High-performing tutorials (15K-45K views, 8-15% engagement)
- ❌ Declining articles (20-70% metric drop)
- 😴 Poor opinions (2K-8K views, 2-6% engagement)
- 💼 Enterprise case studies (high conversions, lower volume)
- 👥 Beginner content (high views, weak conversions)
- 🔍 Search opportunities (rank 2-6, low visibility)
- 🌱 Emerging topics (10%+ growth)

## 🔐 Safety & Constraints

**No Hallucination**:
- Claude receives ONLY aggregated metrics (never raw data)
- All numbers in Claude responses must be traceable to actual data
- Recommendations are grounded in evidence

**Data Handling**:
- Analysis engine is deterministic (no randomness in metrics)
- Each result is reproducible
- Metrics are computed, not estimated

**Error Handling**:
- If Claude service unavailable, system falls back to deterministic reasoning
- All endpoints have error handling and logging
- Graceful degradation

## 🛠️ Key Technologies

**Backend**:
- FastAPI: Modern, async web framework
- Pandas: Data processing and analysis
- Anthropic: Claude AI integration
- Pydantic: Request/response validation

**Frontend**:
- React 18: UI framework
- Vite: Build tool and dev server
- TailwindCSS: Styling
- Recharts: Data visualization
- React Router: Navigation
- Axios: HTTP client
- Lucide React: Icons

## 📚 Example Workflows

### Workflow 1: Check Top Performers
```bash
curl -X POST http://localhost:8000/agent/run

# Returns workflow with top 5 articles, their metrics,
# confidence scores, and recommendations to keep investing
```

### Workflow 2: Get Dashboard
```bash
curl http://localhost:8000/dashboard

# Returns KPIs, performance distribution, trending topics
```

### Workflow 3: Ask a Question
```bash
curl -X POST http://localhost:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"question": "What are the best performing tutorials?"}'

# Returns:
# - Relevant articles found
# - Grounded answer with supporting evidence
# - Key insights
# - Recommendations
```

### Workflow 4: Generate Report
```bash
curl -X POST http://localhost:8000/report

# Returns comprehensive editorial strategy with:
# - Executive summary
# - Performance highlights
# - Key risks
# - Action plan (Continue, Stop, Refresh, etc.)
# - Content gaps
# - Methodology
```

## 🎨 Frontend Features

**Dashboard**:
- Key metrics overview (views, engagement, conversions)
- Top 5 and bottom 5 performers
- Segmented analysis by topic/format/audience
- Alert system for risks

**Report**:
- Executive summary
- Performance highlights with table
- Key risks section
- Action plan visualization
- Export to JSON/HTML

**Chat Interface**:
- Suggested questions
- Message history with confidence scores
- Key insights and recommendations
- RAG-based grounding

**Agent Workflow**:
- 5-phase progress visualization
- Real-time status updates
- Results display for each phase
- Overall confidence score

## 📖 API Documentation

All endpoints are documented in the FastAPI Swagger UI:
```
http://localhost:8000/docs
```

This includes:
- Request/response schemas
- Example payloads
- Error codes
- Try-it-out interface

## 🔧 Configuration

### Environment Variables
```bash
ANTHROPIC_API_KEY=your_key_here
API_HOST=127.0.0.1
API_PORT=8000
FRONTEND_URL=http://localhost:5173
```

### Frontend API URL
Edit `frontend/src/services/api.js` if backend is not on localhost:8000:
```javascript
const API_BASE = import.meta.env.VITE_API_URL || 'http://your-api-url:8000'
```

## 🧪 Testing

### Test Agent Workflow
```python
from backend.services.analysis_engine import AnalysisEngine
from backend.services.planning_engine import PlanningEngine

engine = AnalysisEngine()
analysis = engine.format_analytical_summary()

planner = PlanningEngine(analysis)
plan = planner.editorial_action_plan()

print(f"Top performers: {len(analysis['top_performers'])}")
print(f"Actions planned: {plan['total_actions']}")
```

### Test Chat Service
```python
from backend.services.chat_service import ChatService

service = ChatService()
result = service.retrieval_augmented_answer("What topics are trending?")
print(result['answer'])
```

## 🚀 Deployment

### Docker (Optional)
The project can be containerized:
```dockerfile
# Backend Dockerfile
FROM python:3.11
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY backend/ ./backend
CMD ["uvicorn", "backend.app:app", "--host", "0.0.0.0"]
```

### Production Checklist
- [ ] Set environment variables securely
- [ ] Use production API keys
- [ ] Enable CORS only for trusted origins
- [ ] Add authentication/authorization
- [ ] Set up logging and monitoring
- [ ] Cache responses appropriately
- [ ] Rate limit API endpoints
- [ ] Use HTTPS in production

## 🤝 Contributing

To extend ContentPulse:

1. **Add new analysis metrics**: Edit `analysis_engine.py`
2. **Modify action plan logic**: Edit `planning_engine.py`
3. **Add new endpoints**: Create routes in `backend/routes/`
4. **Create new pages**: Add components in `frontend/src/pages/`

## 📝 Future Improvements

- [ ] Real database integration (SQLite, PostgreSQL)
- [ ] User authentication and multi-tenant support
- [ ] Scheduled agent runs with historical tracking
- [ ] Custom report templates
- [ ] Integration with analytics platforms (Google Analytics, Segment)
- [ ] Real-time notifications for critical changes
- [ ] A/B testing framework for recommendations
- [ ] Custom metric calculations
- [ ] Export to publishing platforms (WordPress, Medium API)
- [ ] Advanced visualization dashboard
- [ ] Mobile app

## 📄 License

MIT License

## 🙋 Support

For issues or questions:
1. Check the API documentation at `/docs`
2. Review backend logs for errors
3. Check browser console for frontend issues
4. Verify `.env` file configuration

---

**ContentPulse** - Autonomous Editorial Intelligence for Content Teams 🚀
