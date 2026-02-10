# Action Recommendation Engine - Prototype

A web-based prototype demonstrating AI-powered action recommendations for customer service teams using semantic search and LLM-based pattern analysis.

## 🎯 What This Prototype Demonstrates

- **Semantic Search**: Natural language queries over customer conversation data
- **AI Recommendations**: Automated action suggestions based on conversation patterns
- **Visual Analytics**: Charts and insights from conversation analysis
- **Evidence Linking**: Supporting conversation snippets for each recommendation

## 🏗️ Architecture

```
┌─────────────────┐     ┌──────────────────┐     ┌─────────────────┐
│  React Frontend │────▶│  FastAPI Backend  │────▶│  Vector DB      │
│  (Vercel)       │     │  (Render/Railway) │     │  (Chroma/Local) │
└─────────────────┘     └──────────────────┘     └─────────────────┘
                               │
                               ▼
                        ┌──────────────┐
                        │  OpenAI API  │
                        │  (Embeddings │
                        │   + GPT-4)   │
                        └──────────────┘
```

## 💰 Cost Structure (Prototype)

| Service | Tier | Cost |
|---------|------|------|
| Frontend Hosting | Vercel Free | $0/month |
| Backend Hosting | Render Free / Railway Trial | $0-5/month |
| Vector Database | Chroma (Local) or Pinecone Free | $0/month |
| OpenAI API | Pay-per-use | ~$1-5 for demo usage |
| **Total** | | **~$1-10/month** |

## 🚀 Quick Start

### Prerequisites

- Node.js 18+ 
- Python 3.9+
- OpenAI API key ([Get one here](https://platform.openai.com/api-keys))

### 1. Clone and Setup

```bash
cd action-recommendation-prototype
```

### 2. Backend Setup

```bash
cd backend
python -m venv venv

# Windows
venv\Scripts\activate

# Mac/Linux
source venv/bin/activate

pip install -r requirements.txt

# Create .env file
copy .env.example .env
# Edit .env and add your OPENAI_API_KEY
```

### 3. Load Sample Data

```bash
python scripts/seed_database.py
```

This will:
- Generate embeddings for 100 sample conversations
- Load them into the vector database
- Takes ~2-3 minutes

### 4. Start Backend

```bash
cd backend
uvicorn app:app --reload
```

Backend runs at `http://localhost:8000`

### 5. Frontend Setup

```bash
cd frontend
npm install
npm start
```

Frontend runs at `http://localhost:3000`

### 6. Try It Out!

Example queries to test:
- "Show me conversations about billing issues"
- "Why are customers frustrated with shipping?"
- "Find complaints about customer service response time"

## 📁 Project Structure

```
action-recommendation-prototype/
├── frontend/                    # React application
│   ├── src/
│   │   ├── components/
│   │   │   ├── QueryInterface.jsx
│   │   │   ├── RecommendationCard.jsx
│   │   │   ├── EvidenceViewer.jsx
│   │   │   └── AnalyticsChart.jsx
│   │   ├── services/
│   │   │   └── api.js
│   │   ├── App.jsx
│   │   └── index.js
│   └── package.json
├── backend/                     # Python FastAPI server
│   ├── app.py                  # Main API endpoints
│   ├── vector_db.py            # Chroma database operations
│   ├── recommendation_engine.py # Pattern detection + LLM
│   ├── requirements.txt
│   └── .env.example
├── data/                       # Sample data
│   └── sample_conversations.json
├── scripts/
│   └── seed_database.py        # Database seeding
└── README.md
```

## 🔧 Configuration

### Environment Variables

Create `backend/.env`:

```env
OPENAI_API_KEY=sk-your-key-here
VECTOR_DB_PATH=./chroma_db
EMBEDDING_MODEL=text-embedding-3-small
LLM_MODEL=gpt-4o-mini
MAX_QUERY_RESULTS=10
```

## 📊 Sample Data

The prototype includes 100+ synthetic customer service conversations covering:
- Billing inquiries and disputes
- Shipping delays and tracking
- Product quality issues
- Account access problems  
- Feature requests
- Cancellation requests

All data is synthetic and safe for demo purposes.

## 🌐 Deployment

### Deploy Frontend (Vercel - Free)

```bash
cd frontend
npm install -g vercel
vercel
```

Follow prompts. Your frontend will be live at `https://your-app.vercel.app`

### Deploy Backend (Render - Free Tier)

1. Push code to GitHub
2. Go to [render.com](https://render.com)
3. Create new "Web Service"
4. Connect your repo
5. Set build command: `pip install -r requirements.txt`
6. Set start command: `uvicorn app:app --host 0.0.0.0 --port $PORT`
7. Add environment variable: `OPENAI_API_KEY`

### Update Frontend API URL

After deploying backend, update `frontend/src/services/api.js`:

```javascript
const API_URL = 'https://your-backend.onrender.com';
```

## 🧪 API Endpoints

### POST `/api/query`
Execute semantic search and get recommendations

```json
{
  "query": "Show me billing complaints",
  "limit": 10
}
```

### GET `/api/health`
Health check endpoint

## 🎨 Features Demonstrated

- ✅ **Natural Language Query**: Semantic search over conversation embeddings
- ✅ **AI Recommendations**: GPT-4 generates actionable recommendations from patterns
- ✅ **Evidence Linking**: Shows actual conversation snippets supporting each insight
- ✅ **Basic Analytics**: Bar charts showing conversation distribution
- ✅ **Responsive UI**: Clean React interface with Tailwind CSS

## 📈 Future Enhancements (Post-Prototype)

- [ ] Real-time conversation indexing
- [ ] Impact prediction scoring
- [ ] Guardian agent for compliance filtering
- [ ] ROI tracking dashboard
- [ ] User authentication
- [ ] Multi-tenant support
- [ ] Advanced visualizations (Epic 1.3)
- [ ] Continuous learning from user feedback (Epic 3.1)

## 🐛 Troubleshooting

**"Module not found" errors**: Make sure you activated virtual environment
**OpenAI API errors**: Check your API key is valid and has credits
**CORS errors**: Backend must be running before frontend
**Slow queries**: First query triggers embedding generation (cached after)

## 📝 License

MIT - See LICENSE file

## 🤝 Contributing

This is a prototype for demonstration. For production implementation, see the full feature spec at `../action-recommendation-engine/09-feature-specs/action-recommendation-engine-v2.md`
