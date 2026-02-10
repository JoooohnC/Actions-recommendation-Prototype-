# Quick Start Guide - Action Recommendation Engine

## Prerequisites Checklist

- [ ] Node.js 18+ installed ([Download](https://nodejs.org))
- [ ] Python 3.9+ installed ([Download](https://python.org))
- [ ] OpenAI API key ([Get one](https://platform.openai.com/api-keys))
- [ ] Git installed (optional, for version control)

## Step-by-Step Setup (Windows)

### 1. Backend Setup (5 minutes)

Open PowerShell in the `backend` directory:

```powershell
cd action-recommendation-prototype\backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
.\venv\Scripts\Activate

# Install dependencies
pip install -r requirements.txt

# Create environment file
copy .env.example .env

# Edit .env file with your OpenAI API key
# Use: notepad .env
# Add: OPENAI_API_KEY=sk-your-key-here
```

### 2. Generate and Load Data (3 minutes)

```powershell
# Generate sample conversations
cd ..\data
python generate_conversations.py

# Seed the database
cd ..\scripts
python seed_database.py
```

You should see output like:
```
✓ Added 120 conversations to vector database
✓ Total conversations in database: 120
```

### 3. Start Backend Server

```powershell
cd ..\backend
uvicorn app:app --reload
```

Backend should be running at: http://localhost:8000

### 4. Frontend Setup (3 minutes)

Open a NEW PowerShell window in the `frontend` directory:

```powershell
cd action-recommendation-prototype\frontend

# Install dependencies (first time only)
npm install

# Start development server
npm start
```

Frontend should automatically open at: http://localhost:3000

## Verify Everything Works

1. Open http://localhost:3000 in your browser
2. Try a sample query: "Show me conversations about billing issues"
3. You should see:
   - Analytics charts
   - AI-generated recommendations
   - Supporting conversation evidence

## Troubleshooting

### "OpenAI API error"
- Check your API key in `backend/.env`
- Verify you have credits: https://platform.openai.com/account/usage

### "Module not found" (Python)
- Make sure virtual environment is activated
- Run `pip install -r requirements.txt` again

### "npm ERR!" (Node)
- Delete `node_modules` folder
- Delete `package-lock.json`
- Run `npm install` again

### "CORS error" in browser
- Make sure backend is running on port 8000
- Check `frontend/src/services/api.js` has correct API URL

### "No conversations in database"
- Run `python scripts/seed_database.py` again
- Check that `data/sample_conversations.json` exists

## Testing Queries

Try these queries to test different features:

```
Show me conversations about billing issues
Why are customers frustrated with shipping?
Find complaints about customer service response time
What are the most common product quality issues?
Show me positive feedback about our support team
Find escalated conversations from premium customers
```

## Next Steps

Once working locally:

1. **Customize data**: Edit `data/generate_conversations.py` to match your domain
2. **Deploy frontend**: Follow README.md instructions for Vercel deployment
3. **Deploy backend**: Follow README.md instructions for Render deployment
4. **Add features**: Reference the full feature spec for Epic 1.3, 2.1, etc.

## Cost Monitoring

Track your OpenAI usage:
- Dashboard: https://platform.openai.com/usage
- Estimated cost for 100 queries: ~$1-$2
- Use GPT-4o-mini (default) to keep costs low

## Getting Help

- Check the main README.md for detailed documentation
- Review API docs: http://localhost:8000/docs
- Check browser console for frontend errors
- Check terminal output for backend errors
