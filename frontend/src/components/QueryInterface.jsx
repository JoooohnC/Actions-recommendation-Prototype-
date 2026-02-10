import React, { useState, useEffect } from 'react';
import { Search, Sparkles, Loader2 } from 'lucide-react';

const QueryInterface = ({ onQuery, isLoading }) => {
  const [query, setQuery] = useState('');
  const [sampleQueries, setSampleQueries] = useState([]);

  const handleSubmit = (e) => {
    e.preventDefault();
    if (query.trim() && !isLoading) {
      onQuery(query);
    }
  };

  const handleSampleClick = (sampleQuery) => {
    setQuery(sampleQuery);
    onQuery(sampleQuery);
  };

  // Sample queries
  useEffect(() => {
    setSampleQueries([
      "Show me conversations about billing issues",
      "Why are customers frustrated with shipping?",
      "Find complaints about customer service response time",
      "What are the most common product quality issues?",
      "Show me positive feedback about our support team"
    ]);
  }, []);

  return (
    <div className="bg-white rounded-lg shadow-md p-6">
      <div className="flex items-center gap-3 mb-4">
        <div className="bg-blue-100 p-2 rounded-lg">
          <Sparkles className="w-6 h-6 text-blue-600" />
        </div>
        <div>
          <h2 className="text-xl font-bold text-gray-900">Ask a Question</h2>
          <p className="text-sm text-gray-600">Discover insights from customer conversations</p>
        </div>
      </div>

      <form onSubmit={handleSubmit} className="mb-4">
        <div className="relative">
          <input
            type="text"
            value={query}
            onChange={(e) => setQuery(e.target.value)}
            placeholder="e.g., Show me conversations about billing issues..."
            className="w-full px-4 py-3 pr-12 border-2 border-gray-300 rounded-lg focus:outline-none focus:border-blue-500 transition-colors"
            disabled={isLoading}
          />
          <button
            type="submit"
            disabled={isLoading || !query.trim()}
            className="absolute right-2 top-1/2 transform -translate-y-1/2 bg-blue-600 text-white p-2 rounded-lg hover:bg-blue-700 disabled:bg-gray-400 disabled:cursor-not-allowed transition-colors"
          >
            {isLoading ? (
              <Loader2 className="w-5 h-5 animate-spin" />
            ) : (
              <Search className="w-5 h-5" />
            )}
          </button>
        </div>
      </form>

      {/* Sample Queries */}
      <div>
        <p className="text-xs font-semibold text-gray-500 uppercase mb-2">Try these examples:</p>
        <div className="flex flex-wrap gap-2">
          {sampleQueries.map((sample, index) => (
            <button
              key={index}
              onClick={() => handleSampleClick(sample)}
              disabled={isLoading}
              className="px-3 py-1.5 bg-gray-100 hover:bg-blue-50 hover:text-blue-700 text-gray-700 text-xs rounded-full border border-gray-300 hover:border-blue-300 transition-colors disabled:opacity-50 disabled:cursor-not-allowed"
            >
              {sample}
            </button>
          ))}
        </div>
      </div>
    </div>
  );
};

export default QueryInterface;
