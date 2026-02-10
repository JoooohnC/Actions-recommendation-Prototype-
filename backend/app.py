"""
FastAPI Backend for Action Recommendation Engine
Provides REST API for semantic search and AI-powered recommendations
"""
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional, List, Dict, Any
from datetime import datetime
import os
from dotenv import load_dotenv

from vector_db import VectorDatabase
from recommendation_engine import RecommendationEngine

# Load environment variables
load_dotenv()

# Initialize FastAPI app
app = FastAPI(
    title="Action Recommendation Engine API",
    description="Semantic search and AI recommendations for customer service conversations",
    version="1.0.0"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, replace with specific origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize components
vector_db = VectorDatabase(
    db_path=os.getenv("VECTOR_DB_PATH", "./chroma_db"),
    collection_name=os.getenv("COLLECTION_NAME", "conversations")
)
recommendation_engine = RecommendationEngine()

# Request/Response Models
class QueryRequest(BaseModel):
    query: str
    limit: Optional[int] = 10
    filters: Optional[Dict[str, Any]] = None

class QueryResponse(BaseModel):
    query: str
    summary: Dict[str, Any]
    recommendations: List[Dict[str, Any]]
    evidence: List[Dict[str, Any]]
    metadata: Dict[str, Any]

class HealthResponse(BaseModel):
    status: str
    timestamp: str
    database_stats: Dict[str, Any]

# API Endpoints

@app.get("/", tags=["Root"])
async def root():
    """Root endpoint with API information"""
    return {
        "name": "Action Recommendation Engine API",
        "version": "1.0.0",
        "status": "running",
        "docs": "/docs"
    }

@app.get("/api/health", response_model=HealthResponse, tags=["Health"])
async def health_check():
    """Health check endpoint with database statistics"""
    try:
        stats = vector_db.get_conversation_stats()
        
        return HealthResponse(
            status="healthy",
            timestamp=datetime.now().isoformat(),
            database_stats=stats
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Health check failed: {str(e)}")

@app.post("/api/query", response_model=QueryResponse, tags=["Query"])
async def query_conversations(request: QueryRequest):
    """
    Execute semantic search and generate AI recommendations
    
    - **query**: Natural language query (e.g., "Show me billing complaints")
    - **limit**: Maximum number of results to return (default: 10)
    - **filters**: Optional metadata filters (e.g., {"category": "billing"})
    """
    try:
        # Validate query
        if not request.query or len(request.query.strip()) < 3:
            raise HTTPException(
                status_code=400, 
                detail="Query must be at least 3 characters"
            )
        
        # 1. Perform semantic search
        search_results = vector_db.semantic_search(
            query=request.query,
            limit=request.limit,
            filters=request.filters
        )
        
        if search_results["count"] == 0:
            return QueryResponse(
                query=request.query,
                summary={
                    "total_conversations": 0,
                    "categories": {},
                    "sentiments": {},
                    "escalation_rate": 0,
                    "resolution_rate": 0
                },
                recommendations=[{
                    "title": "No Results Found",
                    "description": "No conversations matched your query. Try rephrasing or using different keywords.",
                    "rationale": "The semantic search did not find relevant conversations.",
                    "predicted_impact": "Low",
                    "effort": "Low",
                    "success_likelihood": 0
                }],
                evidence=[],
                metadata={
                    "timestamp": datetime.now().isoformat(),
                    "model_used": os.getenv("LLM_MODEL", "gpt-4o-mini")
                }
            )
        
        # 2. Analyze patterns
        patterns = recommendation_engine.analyze_patterns(search_results["results"])
        
        # 3. Generate recommendations
        recommendations = recommendation_engine.generate_recommendations(
            query=request.query,
            patterns=patterns,
            sample_conversations=search_results["results"],
            num_recommendations=3
        )
        
        # 4. Format complete response
        response = recommendation_engine.format_response(
            query=request.query,
            search_results=search_results["results"],
            patterns=patterns,
            recommendations=recommendations
        )
        
        # Add timestamp
        response["metadata"]["timestamp"] = datetime.now().isoformat()
        
        return QueryResponse(**response)
    
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Query processing failed: {str(e)}")

@app.get("/api/sample-queries", tags=["Query"])
async def get_sample_queries():
    """Get sample queries to try"""
    return {
        "sample_queries": [
            "Show me conversations about billing issues",
            "Why are customers frustrated with shipping?",
            "Find complaints about customer service response time",
            "What are the most common product quality issues?",
            "Show me escalated conversations from the last month",
            "Which conversations mention refunds or cancellations?",
            "Find positive feedback about our support team",
            "Show me unresolved technical support issues"
        ]
    }

@app.get("/api/stats", tags=["Analytics"])
async def get_statistics():
    """Get overall conversation statistics"""
    try:
        stats = vector_db.get_conversation_stats()
        return {
            "database_stats": stats,
            "timestamp": datetime.now().isoformat()
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to retrieve statistics: {str(e)}")

# Error handlers
@app.exception_handler(404)
async def not_found_handler(request, exc):
    return {
        "error": "Endpoint not found",
        "path": str(request.url),
        "message": "Please check the API documentation at /docs"
    }

# Run with: uvicorn app:app --reload
if __name__ == "__main__":
    import uvicorn
    port = int(os.getenv("PORT", 8000))
    host = os.getenv("HOST", "0.0.0.0")
    
    print(f"""
    ╔═══════════════════════════════════════════════════════╗
    ║  Action Recommendation Engine API                     ║
    ║  Running on: http://{host}:{port}                    ║
    ║  Docs: http://{host}:{port}/docs                     ║
    ╚═══════════════════════════════════════════════════════╝
    """)
    
    uvicorn.run(app, host=host, port=port)
