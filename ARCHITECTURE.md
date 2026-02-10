# Architecture Overview

## System Components

```
┌─────────────────────────────────────────────────────────────┐
│                        USER BROWSER                         │
│                    http://localhost:3000                    │
└─────────────────────┬───────────────────────────────────────┘
                      │
                      │ HTTP Requests (REST API)
                      │
┌─────────────────────▼───────────────────────────────────────┐
│                   REACT FRONTEND                            │
│  ┌──────────────────────────────────────────────────────┐  │
│  │  Components:                                          │  │
│  │  - QueryInterface: Search input                      │  │
│  │  - RecommendationCard: AI suggestions                │  │
│  │  - EvidenceViewer: Conversation snippets             │  │
│  │  - AnalyticsChart: Data visualization                │  │
│  └──────────────────────────────────────────────────────┘  │
│                                                              │
│  Services:                                                  │
│  - api.js: HTTP client (Axios)                             │
└─────────────────────┬────────────────────────────────────────┘
                      │
                      │ POST /api/query
                      │
┌─────────────────────▼────────────────────────────────────────┐
│                   FASTAPI BACKEND                            │
│                  http://localhost:8000                       │
│  ┌──────────────────────────────────────────────────────┐  │
│  │  API Endpoints (app.py):                             │  │
│  │  - POST /api/query: Execute search + recommendations │  │
│  │  - GET  /api/health: Health check                    │  │
│  │  - GET  /api/stats: Database statistics              │  │
│  └──────────────────────────────────────────────────────┘  │
│                                                              │
│  Core Modules:                                              │
│  ┌──────────────────┐  ┌────────────────────────────────┐  │
│  │  vector_db.py    │  │  recommendation_engine.py      │  │
│  │                  │  │                                │  │
│  │  - Semantic      │  │  - Pattern Detection           │  │
│  │    Search        │  │  - LLM Integration            │  │
│  │  - ChromaDB      │  │  - Recommendation Generation   │  │
│  │    Operations    │  │  - Impact Prediction           │  │
│  └────────┬─────────┘  └──────────┬─────────────────────┘  │
└───────────┼────────────────────────┼────────────────────────┘
            │                        │
            │                        │
┌───────────▼────────────┐  ┌────────▼────────────────┐
│   CHROMADB (Local)     │  │    OPENAI API           │
│                        │  │                         │
│  - Vector Store        │  │  - text-embedding-3-    │
│  - 120 Conversations   │  │    small (embeddings)   │
│  - Embeddings          │  │                         │
│  - Metadata            │  │  - gpt-4o-mini          │
│                        │  │    (recommendations)    │
└────────────────────────┘  └─────────────────────────┘
```

## Data Flow

### Query Processing Flow

1. **User Input** → User enters natural language query
2. **Frontend** → Sends POST request to `/api/query`
3. **Backend** → Receives query
4. **Vector Search** → 
   - Generate query embedding (OpenAI)
   - Search ChromaDB for similar conversations
   - Return top N results with metadata
5. **Pattern Analysis** →
   - Analyze category distribution
   - Calculate sentiment breakdown
   - Compute escalation/resolution rates
6. **Recommendation Generation** →
   - Send patterns + sample conversations to GPT-4o-mini
   - Generate 3 actionable recommendations
   - Include impact scores and rationale
7. **Response Formation** →
   - Combine all components
   - Format for frontend consumption
8. **Frontend Display** →
   - Render analytics charts
   - Display recommendations
   - Show conversation evidence

### Database Seeding Flow

1. **Generate Data** → `python data/generate_conversations.py`
   - Creates 120 synthetic conversations
   - Varied categories, sentiments, metadata
2. **Seed Database** → `python scripts/seed_database.py`
   - Loads conversations from JSON
   - Generates embeddings via OpenAI
   - Stores in ChromaDB collection

## Technology Choices

### Why ChromaDB?
- ✅ Free and runs locally (no external service)
- ✅ Auto-generates embeddings or accepts pre-computed
- ✅ Persistent storage (SQLite-backed)
- ✅ Easy to query with metadata filters
- ❌ Not suitable for production scale (use Pinecone/Weaviate for production)

### Why GPT-4o-mini?
- ✅ 90% cheaper than GPT-4
- ✅ Fast response times (<2 seconds)
- ✅ Strong reasoning for recommendations
- ✅ JSON mode for structured output
- Estimated cost: **$0.15 per 1000 input tokens**

### Why text-embedding-3-small?
- ✅ 5x cheaper than ada-002
- ✅ Better performance on benchmarks
- ✅ 1536 dimensions (good balance)
- Estimated cost: **$0.02 per 1M tokens**

### Why React + Tailwind?
- ✅ Fast development with component library
- ✅ Responsive design out of the box
- ✅ Easy deployment to Vercel (free tier)
- ✅ Modern, clean UI

## Scalability Considerations

### Current (Prototype)
- Local ChromaDB → ~1000 conversations max
- No caching → Every query hits OpenAI
- Single-instance FastAPI → No load balancing

### Production Improvements
1. **Vector Database**: Migrate to Pinecone or Weaviate
2. **Caching**: Redis for frequently-used queries
3. **Async Processing**: Celery for background jobs
4. **Load Balancing**: Multiple FastAPI instances
5. **Monitoring**: OpenTelemetry + Prometheus
6. **Authentication**: JWT tokens, role-based access
7. **Rate Limiting**: Prevent OpenAI API overuse

## Cost Breakdown (Prototype Usage)

| Component | Usage | Cost |
|-----------|-------|------|
| **OpenAI Embeddings** | 120 conversations × 500 tokens | $0.01 |
| **OpenAI LLM** | 100 queries × 1000 tokens | $1.50 |
| **Hosting (Vercel)** | Frontend | $0 (free tier) |
| **Hosting (Render)** | Backend | $0 (free tier) |
| **ChromaDB** | Local | $0 |
| **Total Monthly** | Light usage (100 queries) | **~$2-5** |

## Security Considerations

### Current Implementation
- ⚠️ CORS open to all origins (dev mode)
- ⚠️ No authentication
- ⚠️ API key in environment variable (good)
- ⚠️ No rate limiting

### Production Hardening
1. Lock down CORS to specific domains
2. Add API key authentication
3. Implement rate limiting (per user/IP)
4. Use secrets manager (AWS Secrets Manager, Azure Key Vault)
5. Add input validation and sanitization
6. Enable HTTPS only
7. Audit logging for all queries

## Future Enhancements

From feature spec:
- **Epic 1.3**: Advanced visualizations (heatmaps, trends over time)
- **Epic 2.1**: Impact prediction ML model
- **Epic 2.3**: Guardian agent for compliance filtering
- **Epic 3.1**: Continuous learning from user feedback
- **Epic 3.2**: ROI tracking and outcome measurement

## Performance Benchmarks

Based on local testing:

| Operation | Time |
|-----------|------|
| Query embedding generation | ~200ms |
| ChromaDB semantic search | ~100ms |
| LLM recommendation generation | ~2-4s |
| **Total query time** | **~2.5-5s** |
| Frontend render | ~100ms |

**Target**: <120s (from feature spec) ✅ **Achieved**: ~5s
