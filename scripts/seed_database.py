"""
Database Seeding Script
Loads sample conversations into ChromaDB vector database
"""
import sys
import json
from pathlib import Path
import os

# Add backend directory to path
script_dir = Path(__file__).parent
backend_dir = script_dir.parent / "backend"
data_dir = script_dir.parent / "data"
sys.path.insert(0, str(backend_dir))

# Load environment variables
from dotenv import load_dotenv
env_path = backend_dir / ".env"
load_dotenv(env_path)

from vector_db import VectorDatabase

def load_conversations():
    """Load conversation data from JSON file"""
    # Check if we need to generate conversations first
    conv_file = data_dir / "sample_conversations.json"
    
    if not conv_file.exists():
        print("Conversation data not found. Generating conversations...")
        import subprocess
        subprocess.run([sys.executable, str(data_dir / "generate_conversations.py")])
    
    with open(conv_file, 'r', encoding='utf-8') as f:
        conversations = json.load(f)
    
    return conversations

def seed_database():
    """Seed the vector database with sample conversations"""
    print("="* 60)
    print("  Database Seeding Script")
    print("="* 60)
    
    # Check for OpenAI API key
    if not os.getenv("OPENAI_API_KEY"):
        print("\n❌ Error: OPENAI_API_KEY not found in environment variables")
        print("\nPlease:")
        print("1. Copy backend/.env.example to backend/.env")
        print("2. Add your OpenAI API key to backend/.env")
        print("3. Run this script again")
        return
    
    print("\n1. Loading conversations...")
    conversations = load_conversations()
    print(f"   ✓ Loaded {len(conversations)} conversations")
    
    print("\n2. Initializing vector database...")
    db_path = os.getenv("VECTOR_DB_PATH", str(backend_dir / "chroma_db"))
    collection_name = os.getenv("COLLECTION_NAME", "conversations")
    
    vector_db = VectorDatabase(db_path=db_path, collection_name=collection_name)
    print(f"   ✓ Database initialized at: {db_path}")
    
    # Check if collection already has data
    existing_count = vector_db.collection.count()
    if existing_count > 0:
        print(f"\n   ⚠ Collection already contains {existing_count} conversations")
        response = input("   Do you want to clear and re-seed? (yes/no): ")
        if response.lower() in ['yes', 'y']:
            print("   Clearing existing data...")
            vector_db.clear_collection()
        else:
            print("   Keeping existing data. Exiting.")
            return
    
    print("\n3. Adding conversations to vector database...")
    print("   (This may take a few minutes as embeddings are generated...)")
    
    try:
        vector_db.add_conversations(conversations)
        print(f"   ✓ Successfully added {len(conversations)} conversations")
    except Exception as e:
        print(f"\n❌ Error adding conversations: {str(e)}")
        print("\nTroubleshooting:")
        print("- Verify your OpenAI API key is valid and has credits")
        print("- Check your internet connection")
        print("- Review the error message above for details")
        return
    
    print("\n4. Verifying database...")
    stats = vector_db.get_conversation_stats()
    print(f"   ✓ Total conversations in database: {stats['total_conversations']}")
    
    print("\n5. Category distribution:")
    for category, count in sorted(stats['categories'].items()):
        print(f"   - {category}: {count}")
    
    print("\n6. Sentiment distribution:")
    for sentiment, count in sorted(stats['sentiments'].items()):
        print(f"   - {sentiment}: {count}")
    
    print("\n" + "="* 60)
    print("  ✓ Database seeding complete!")
    print("="* 60)
    print("\nNext steps:")
    print("1. Start the backend: cd backend && uvicorn app:app --reload")
    print("2. Start the frontend: cd frontend && npm start")
    print("3. Try a sample query: 'Show me billing complaints'")
    print("\n")

if __name__ == "__main__":
    seed_database()
