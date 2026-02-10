"""
Vector Database Operations using ChromaDB
Handles embedding storage, semantic search, and conversation retrieval
"""
import os
import chromadb
from chromadb.config import Settings
from openai import OpenAI
from typing import List, Dict, Any, Optional
from datetime import datetime
import json

class VectorDatabase:
    """Manages vector database operations for conversation search"""
    
    def __init__(self, db_path: str = "./chroma_db", collection_name: str = "conversations"):
        self.db_path = db_path
        self.collection_name = collection_name
        self.client = chromadb.PersistentClient(
            path=db_path,
            settings=Settings(anonymized_telemetry=False)
        )
        self.openai_client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        self.embedding_model = os.getenv("EMBEDDING_MODEL", "text-embedding-3-small")
        
        # Get or create collection
        self.collection = self.client.get_or_create_collection(
            name=collection_name,
            metadata={"hnsw:space": "cosine"}
        )
    
    def generate_embedding(self, text: str) -> List[float]:
        """Generate embedding for text using OpenAI"""
        response = self.openai_client.embeddings.create(
            model=self.embedding_model,
            input=text
        )
        return response.data[0].embedding
    
    def add_conversations(self, conversations: List[Dict[str, Any]]) -> None:
        """
        Add conversations to the vector database
        
        Args:
            conversations: List of conversation dicts with keys:
                - id: Unique conversation ID
                - transcript: Full conversation text
                - metadata: Dict with category, sentiment, date, etc.
        """
        ids = []
        documents = []
        metadatas = []
        
        for conv in conversations:
            ids.append(str(conv["id"]))
            documents.append(conv["transcript"])
            
            # Prepare metadata (ChromaDB requires string/number/bool values)
            metadata = {
                "category": conv.get("category", "unknown"),
                "sentiment": conv.get("sentiment", "neutral"),
                "date": conv.get("date", datetime.now().isoformat()),
                "customer_tier": conv.get("customer_tier", "standard"),
                "issue_resolved": str(conv.get("issue_resolved", False)),
                "escalated": str(conv.get("escalated", False)),
            }
            
            # Add customer_id if available
            if "customer_id" in conv:
                metadata["customer_id"] = conv["customer_id"]
                
            metadatas.append(metadata)
        
        # Add to collection (ChromaDB generates embeddings if not provided)
        # For our use case, we'll let ChromaDB handle it or pre-generate
        self.collection.add(
            ids=ids,
            documents=documents,
            metadatas=metadatas
        )
        
        print(f"✓ Added {len(conversations)} conversations to vector database")
    
    def semantic_search(
        self, 
        query: str, 
        limit: int = 10,
        filters: Optional[Dict[str, Any]] = None
    ) -> Dict[str, Any]:
        """
        Perform semantic search over conversations
        
        Args:
            query: Natural language query
            limit: Maximum number of results to return
            filters: Optional metadata filters (e.g., {"category": "billing"})
        
        Returns:
            Dict with:
                - results: List of matching conversations with metadata
                - count: Total results found
                - query: Original query
        """
        # Query collection
        results = self.collection.query(
            query_texts=[query],
            n_results=limit,
            where=filters,
            include=["documents", "metadatas", "distances"]
        )
        
        # Format results
        formatted_results = []
        if results["ids"] and results["ids"][0]:
            for i in range(len(results["ids"][0])):
                formatted_results.append({
                    "id": results["ids"][0][i],
                    "transcript": results["documents"][0][i],
                    "metadata": results["metadatas"][0][i],
                    "similarity_score": round(1 - results["distances"][0][i], 3),  # Convert distance to similarity
                })
        
        return {
            "results": formatted_results,
            "count": len(formatted_results),
            "query": query
        }
    
    def get_conversation_stats(self) -> Dict[str, Any]:
        """Get statistics about conversations in the database"""
        count = self.collection.count()
        
        # Get sample to analyze categories
        sample = self.collection.get(limit=1000, include=["metadatas"])
        
        categories = {}
        sentiments = {}
        
        if sample["metadatas"]:
            for metadata in sample["metadatas"]:
                # Count categories
                cat = metadata.get("category", "unknown")
                categories[cat] = categories.get(cat, 0) + 1
                
                # Count sentiments
                sent = metadata.get("sentiment", "neutral")
                sentiments[sent] = sentiments.get(sent, 0) + 1
        
        return {
            "total_conversations": count,
            "categories": categories,
            "sentiments": sentiments
        }
    
    def clear_collection(self):
        """Clear all data from the collection (useful for re-seeding)"""
        self.client.delete_collection(self.collection_name)
        self.collection = self.client.get_or_create_collection(
            name=self.collection_name,
            metadata={"hnsw:space": "cosine"}
        )
        print(f"✓ Cleared collection: {self.collection_name}")
