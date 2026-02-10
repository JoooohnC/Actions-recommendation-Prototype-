import React, { useState } from 'react';
import { Zap, AlertCircle, CheckCircle } from 'lucide-react';
import QueryInterface from './components/QueryInterface';
import RecommendationCard from './components/RecommendationCard';
import EvidenceViewer from './components/EvidenceViewer';
import AnalyticsChart from './components/AnalyticsChart';
import { queryConversations } from './services/api';
import './App.css';

function App() {
  const [results, setResults] = useState(null);
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState(null);

  const handleQuery = async (query) => {
    setIsLoading(true);
    setError(null);
    
    try {
      const data = await queryConversations(query);
      setResults(data);
    } catch (err) {
      console.error('Query error:', err);
      setError(
        err.response?.data?.detail || 
        'Failed to process query. Make sure the backend is running.'
      );
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100">
      {/* Header */}
      <header className="bg-white shadow-sm border-b border-gray-200">
        <div className="max-w-7xl mx-auto px-4 py-6">
          <div className="flex items-center gap-3">
            <div className="bg-gradient-to-br from-blue-600 to-indigo-600 p-3 rounded-lg">
              <Zap className="w-8 h-8 text-white" />
            </div>
            <div>
              <h1 className="text-3xl font-bold text-gray-900">Action Recommendation Engine</h1>
              <p className="text-gray-600">AI-powered insights from customer conversations</p>
            </div>
          </div>
        </div>
      </header>

      {/* Main Content */}
      <main className="max-w-7xl mx-auto px-4 py-8">
        {/* Query Interface */}
        <div className="mb-8">
          <QueryInterface onQuery={handleQuery} isLoading={isLoading} />
        </div>

        {/* Loading State */}
        {isLoading && (
          <div className="bg-white rounded-lg shadow-md p-12 text-center">
            <div className="inline-block animate-spin rounded-full h-12 w-12 border-4 border-blue-500 border-t-transparent mb-4"></div>
            <p className="text-gray-600 font-medium">Analyzing conversations...</p>
            <p className="text-sm text-gray-500 mt-2">This may take a few moments</p>
          </div>
        )}

        {/* Error State */}
        {error && (
          <div className="bg-red-50 border-l-4 border-red-500 rounded-lg p-6 mb-8">
            <div className="flex items-start gap-3">
              <AlertCircle className="w-6 h-6 text-red-500 flex-shrink-0 mt-0.5" />
              <div>
                <h3 className="font-bold text-red-900 mb-1">Error</h3>
                <p className="text-red-700">{error}</p>
                <p className="text-sm text-red-600 mt-2">
                  Make sure the backend server is running on port 8000
                </p>
              </div>
            </div>
          </div>
        )}

        {/* Results */}
        {results && !isLoading && (
          <div className="space-y-8">
            {/* Success Message */}
            <div className="bg-green-50 border-l-4 border-green-500 rounded-lg p-4">
              <div className="flex items-center gap-2">
                <CheckCircle className="w-5 h-5 text-green-600" />
                <p className="text-green-900 font-medium">
                  Analysis complete! Found {results.summary.total_conversations} relevant conversations
                </p>
              </div>
            </div>

            {/* Analytics Chart */}
            <AnalyticsChart summary={results.summary} />

            {/* Recommendations */}
            <div className="space-y-6">
              <div className="flex items-center gap-2">
                <h2 className="text-2xl font-bold text-gray-900">Recommended Actions</h2>
                <span className="bg-blue-100 text-blue-800 px-3 py-1 rounded-full text-sm font-semibold">
                  {results.recommendations?.length || 0} suggestions
                </span>
              </div>
              
              <div className="space-y-4">
                {results.recommendations && results.recommendations.length > 0 ? (
                  results.recommendations.map((rec, index) => (
                    <RecommendationCard 
                      key={index} 
                      recommendation={rec} 
                      index={index}
                    />
                  ))
                ) : (
                  <div className="bg-gray-50 rounded-lg p-8 text-center">
                    <p className="text-gray-600">No recommendations generated</p>
                  </div>
                )}
              </div>
            </div>

            {/* Evidence */}
            <div>
              <EvidenceViewer evidence={results.evidence} />
            </div>

            {/* Metadata */}
            {results.metadata && (
              <div className="bg-gray-50 rounded-lg p-4 text-xs text-gray-600">
                <div className="flex items-center justify-between">
                  <span>Query: "{results.query}"</span>
                  <span>Model: {results.metadata.model_used}</span>
                  <span>
                    Generated: {new Date(results.metadata.timestamp).toLocaleString()}
                  </span>
                </div>
              </div>
            )}
          </div>
        )}

        {/* Welcome State */}
        {!results && !isLoading && !error && (
          <div className="bg-white rounded-lg shadow-md p-12 text-center">
            <div className="bg-gradient-to-br from-blue-100 to-indigo-100 w-20 h-20 rounded-full flex items-center justify-center mx-auto mb-6">
              <Sparkles className="w-10 h-10 text-blue-600" />
            </div>
            <h2 className="text-2xl font-bold text-gray-900 mb-3">
              Welcome to the Action Recommendation Engine
            </h2>
            <p className="text-gray-600 max-w-2xl mx-auto mb-6">
              Ask natural language questions about customer conversations and receive AI-powered 
              recommendations backed by real data. Our semantic search analyzes conversation patterns 
              to surface actionable insights.
            </p>
            <div className="inline-flex items-center gap-2 text-sm text-blue-600 font-medium">
              <div className="w-2 h-2 bg-green-500 rounded-full animate-pulse"></div>
              System ready - Try a sample query above
            </div>
          </div>
        )}
      </main>

      {/* Footer */}
      <footer className="bg-white border-t border-gray-200 mt-16">
        <div className="max-w-7xl mx-auto px-4 py-6 text-center text-sm text-gray-600">
          <p>Action Recommendation Engine Prototype v1.0 • Powered by OpenAI & ChromaDB</p>
        </div>
      </footer>
    </div>
  );
}

export default App;
