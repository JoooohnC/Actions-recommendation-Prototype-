# Backend - Action Recommendation Engine

Python FastAPI backend providing semantic search and AI-powered recommendations.

## Architecture

- **Framework**: FastAPI
- **Vector Database**: ChromaDB (local/persistent)
- **Embeddings**: OpenAI text-embedding-3-small
- **LLM**: OpenAI GPT-4o-mini
- **Python Version**: 3.9+

## API Endpoints

### `POST /api/query`
Execute semantic search and generate recommendations.

**Request:**
```json
{
  "query": "Show me billing complaints",
  "limit": 10
}
```

**Response:**
```json
{
  "query": "...",
  "summary": {
    "total_conversations": 42,
    "categories": {...},
    "sentiments": {...},
    "escalation_rate": 15.2,
    "resolution_rate": 78.5
  },
  "recommendations": [...],
  "evidence": [...],
  "metadata": {...}
}
```

### `GET /api/health`
Health check and database statistics.

### `GET /api/sample-queries`
Get example queries to try.

### `GET /api/stats`
Get overall database statistics.

## Development

```bash
# Setup
python -m venv venv
source venv/bin/activate  # or .\venv\Scripts\Activate on Windows
pip install -r requirements.txt

# Configure
cp .env.example .env
# Add your OPENAI_API_KEY to .env

# Run
uvicorn app:app --reload
```

Server runs at http://localhost:8000

API docs available at http://localhost:8000/docs

## Environment Variables

```env
OPENAI_API_KEY=sk-...          # Required
VECTOR_DB_PATH=./chroma_db     # Database location
COLLECTION_NAME=conversations   # Collection name
EMBEDDING_MODEL=text-embedding-3-small
LLM_MODEL=gpt-4o-mini          # Use mini for cost efficiency
MAX_QUERY_RESULTS=10
```

## Database Management

```bash
# Clear and re-seed database
python scripts/seed_database.py

# Generate new conversation data
python data/generate_conversations.py
```

## Deployment (Render)

1. Push code to GitHub
2. Create new Web Service on Render
3. Configure:
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `cd backend && uvicorn app:app --host 0.0.0.0 --port $PORT`
4. Add environment variables (especially OPENAI_API_KEY)

**Note**: ChromaDB data won't persist on free tier. Use Pinecone for production.

## Cost Optimization

- Using `gpt-4o-mini` instead of `gpt-4` (90% cost reduction)
- Using `text-embedding-3-small` for embeddings
- Caching vector embeddings in ChromaDB
- Estimated cost per 100 queries: **$1-2**

## Testing

```bash
# Test health endpoint
curl http://localhost:8000/api/health

# Test query endpoint
curl -X POST http://localhost:8000/api/query \
  -H "Content-Type: application/json" \
  -d '{"query": "billing issues", "limit": 5}'
```
