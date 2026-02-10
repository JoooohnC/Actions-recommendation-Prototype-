import React from 'react';
import { TrendingUp, TrendingDown, AlertCircle, CheckCircle } from 'lucide-react';

const RecommendationCard = ({ recommendation, index }) => {
  const getImpactColor = (impact) => {
    switch (impact?.toLowerCase()) {
      case 'high': return 'bg-red-100 text-red-800 border-red-300';
      case 'medium': return 'bg-yellow-100 text-yellow-800 border-yellow-300';
      case 'low': return 'bg-green-100 text-green-800 border-green-300';
      default: return 'bg-gray-100 text-gray-800 border-gray-300';
    }
  };

  const getEffortColor = (effort) => {
    switch (effort?.toLowerCase()) {
      case 'high': return 'text-red-600';
      case 'medium': return 'text-yellow-600';
      case 'low': return 'text-green-600';
      default: return 'text-gray-600';
    }
  };

  const getSuccessIcon = (likelihood) => {
    if (likelihood >= 70) return <TrendingUp className="w-4 h-4 text-green-600" />;
    if (likelihood >= 40) return <AlertCircle className="w-4 h-4 text-yellow-600" />;
    return <TrendingDown className="w-4 h-4 text-red-600" />;
  };

  return (
    <div className="bg-white rounded-lg shadow-md p-6 border-l-4 border-blue-500 hover:shadow-lg transition-shadow">
      {/* Header */}
      <div className="flex items-start justify-between mb-3">
        <div className="flex-1">
          <div className="flex items-center gap-2 mb-2">
            <span className="text-sm font-semibold text-gray-500">#{index + 1}</span>
            <h3 className="text-lg font-bold text-gray-900">{recommendation.title}</h3>
          </div>
          <p className="text-gray-700 leading-relaxed">{recommendation.description}</p>
        </div>
      </div>

      {/* Rationale */}
      <div className="bg-blue-50 border-l-4 border-blue-400 p-3 my-4">
        <p className="text-sm text-gray-700">
          <span className="font-semibold">Why this matters:</span> {recommendation.rationale}
        </p>
      </div>

      {/* Metrics */}
      <div className="grid grid-cols-3 gap-4 mt-4">
        {/* Impact */}
        <div className="text-center">
          <div className="text-xs font-semibold text-gray-500 uppercase mb-1">Impact</div>
          <span className={`inline-block px-3 py-1 rounded-full text-xs font-bold border ${getImpactColor(recommendation.predicted_impact)}`}>
            {recommendation.predicted_impact || 'Medium'}
          </span>
        </div>

        {/* Effort */}
        <div className="text-center">
          <div className="text-xs font-semibold text-gray-500 uppercase mb-1">Effort</div>
          <span className={`text-sm font-bold ${getEffortColor(recommendation.effort)}`}>
            {recommendation.effort || 'Medium'}
          </span>
        </div>

        {/* Success Likelihood */}
        <div className="text-center">
          <div className="text-xs font-semibold text-gray-500 uppercase mb-1">Success</div>
          <div className="flex items-center justify-center gap-1">
            {getSuccessIcon(recommendation.success_likelihood)}
            <span className="text-sm font-bold text-gray-900">
              {recommendation.success_likelihood || 50}%
            </span>
          </div>
        </div>
      </div>
    </div>
  );
};

export default RecommendationCard;
