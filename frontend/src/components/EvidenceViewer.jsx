import React from 'react';
import { MessageSquare, Calendar, Tag, ThumbsUp, ThumbsDown } from 'lucide-react';

const EvidenceViewer = ({ evidence }) => {
  const getSentimentColor = (sentiment) => {
    switch (sentiment?.toLowerCase()) {
      case 'positive': return 'bg-green-100 text-green-800';
      case 'negative': return 'bg-red-100 text-red-800';
      case 'neutral': return 'bg-gray-100 text-gray-800';
      default: return 'bg-gray-100 text-gray-800';
    }
  };

  const getSentimentIcon = (sentiment) => {
    switch (sentiment?.toLowerCase()) {
      case 'positive': return <ThumbsUp className="w-4 h-4" />;
      case 'negative': return <ThumbsDown className="w-4 h-4" />;
      default: return <MessageSquare className="w-4 h-4" />;
    }
  };

  const formatDate = (dateString) => {
    try {
      const date = new Date(dateString);
      return date.toLocaleDateString('en-US', { month: 'short', day: 'numeric', year: 'numeric' });
    } catch {
      return dateString;
    }
  };

  if (!evidence || evidence.length === 0) {
    return (
      <div className="bg-gray-50 rounded-lg p-8 text-center">
        <MessageSquare className="w-12 h-12 text-gray-400 mx-auto mb-3" />
        <p className="text-gray-600">No conversation evidence available</p>
      </div>
    );
  }

  return (
    <div className="space-y-4">
      <div className="flex items-center justify-between mb-4">
        <h3 className="text-lg font-bold text-gray-900 flex items-center gap-2">
          <MessageSquare className="w-5 h-5" />
          Supporting Evidence ({evidence.length} conversations)
        </h3>
      </div>

      <div className="space-y-3">
        {evidence.map((item, index) => (
          <div
            key={item.id || index}
            className="bg-white rounded-lg shadow p-4 border border-gray-200 hover:border-blue-300 transition-colors"
          >
            {/* Metadata Header */}
            <div className="flex items-center gap-3 mb-3 flex-wrap">
              <span className={`inline-flex items-center gap-1 px-2 py-1 rounded-full text-xs font-semibold ${getSentimentColor(item.sentiment)}`}>
                {getSentimentIcon(item.sentiment)}
                {item.sentiment || 'neutral'}
              </span>
              
              <span className="inline-flex items-center gap-1 px-2 py-1 bg-blue-50 text-blue-700 rounded text-xs font-medium">
                <Tag className="w-3 h-3" />
                {item.category || 'uncategorized'}
              </span>

              <span className="inline-flex items-center gap-1 text-xs text-gray-500">
                <Calendar className="w-3 h-3" />
                {formatDate(item.date)}
              </span>

              {item.similarity_score !== undefined && (
                <span className="inline-flex items-center px-2 py-1 bg-purple-50 text-purple-700 rounded text-xs font-medium ml-auto">
                  {(item.similarity_score * 100).toFixed(0)}% match
                </span>
              )}
            </div>

            {/* Conversation Excerpt */}
            <div className="bg-gray-50 rounded p-3 border-l-4 border-blue-400">
              <p className="text-sm text-gray-700 leading-relaxed whitespace-pre-line">
                {item.excerpt || item.transcript || 'No transcript available'}
              </p>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
};

export default EvidenceViewer;
