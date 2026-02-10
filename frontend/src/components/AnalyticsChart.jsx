import React from 'react';
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer, Cell } from 'recharts';
import { PieChart, Pie } from 'recharts';

const COLORS = ['#3B82F6', '#10B981', '#F59E0B', '#EF4444', '#8B5CF6', '#EC4899'];

const AnalyticsChart = ({ summary }) => {
  if (!summary) return null;

  // Prepare data for category chart
  const categoryData = Object.entries(summary.categories || {}).map(([name, value]) => ({
    name: name.replace('_', ' ').toUpperCase(),
    count: value,
    percentage: value.toFixed(1)
  }));

  // Prepare data for sentiment chart
  const sentimentData = Object.entries(summary.sentiments || {}).map(([name, value]) => ({
    name: name.charAt(0).toUpperCase() + name.slice(1),
    value: value,
    percentage: value.toFixed(1)
  }));

  const getSentimentColor = (name) => {
    switch(name.toLowerCase()) {
      case 'positive': return '#10B981';
      case 'negative': return '#EF4444';
      case 'neutral': return '#6B7280';
      default: return '#3B82F6';
    }
  };

  return (
    <div className="bg-white rounded-lg shadow-md p-6">
      <h3 className="text-lg font-bold text-gray-900 mb-6">Conversation Analytics</h3>
      
      {/* Summary Stats */}
      <div className="grid grid-cols-2 md:grid-cols-4 gap-4 mb-8">
        <div className="bg-blue-50 rounded-lg p-4 text-center">
          <div className="text-3xl font-bold text-blue-600">{summary.total_conversations}</div>
          <div className="text-sm text-gray-600 mt-1">Total Conversations</div>
        </div>
        
        <div className="bg-green-50 rounded-lg p-4 text-center">
          <div className="text-3xl font-bold text-green-600">{summary.resolution_rate}%</div>
          <div className="text-sm text-gray-600 mt-1">Resolution Rate</div>
        </div>
        
        <div className="bg-yellow-50 rounded-lg p-4 text-center">
          <div className="text-3xl font-bold text-yellow-600">{summary.escalation_rate}%</div>
          <div className="text-sm text-gray-600 mt-1">Escalation Rate</div>
        </div>

        <div className="bg-purple-50 rounded-lg p-4 text-center">
          <div className="text-3xl font-bold text-purple-600">
            {categoryData.length > 0 ? categoryData[0].name : 'N/A'}
          </div>
          <div className="text-sm text-gray-600 mt-1">Top Category</div>
        </div>
      </div>

      {/* Charts */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-8">
        {/* Category Distribution */}
        <div>
          <h4 className="text-sm font-semibold text-gray-700 mb-4">Category Distribution</h4>
          <ResponsiveContainer width="100%" height={250}>
            <BarChart data={categoryData}>
              <CartesianGrid strokeDasharray="3 3" />
              <XAxis 
                dataKey="name" 
                angle={-45} 
                textAnchor="end" 
                height={80}
                style={{ fontSize: '11px' }}
              />
              <YAxis />
              <Tooltip 
                formatter={(value) => `${value}%`}
                contentStyle={{ backgroundColor: '#fff', border: '1px solid #E5E7EB' }}
              />
              <Bar dataKey="percentage" fill="#3B82F6" radius={[8, 8, 0, 0]}>
                {categoryData.map((entry, index) => (
                  <Cell key={`cell-${index}`} fill={COLORS[index % COLORS.length]} />
                ))}
              </Bar>
            </BarChart>
          </ResponsiveContainer>
        </div>

        {/* Sentiment Distribution */}
        <div>
          <h4 className="text-sm font-semibold text-gray-700 mb-4">Sentiment Distribution</h4>
          <ResponsiveContainer width="100%" height={250}>
            <PieChart>
              <Pie
                data={sentimentData}
                cx="50%"
                cy="50%"
                labelLine={false}
                label={({ name, percentage }) => `${name}: ${percentage}%`}
                outerRadius={80}
                fill="#8884d8"
                dataKey="value"
              >
                {sentimentData.map((entry, index) => (
                  <Cell key={`cell-${index}`} fill={getSentimentColor(entry.name)} />
                ))}
              </Pie>
              <Tooltip formatter={(value) => `${value.toFixed(1)}%`} />
            </PieChart>
          </ResponsiveContainer>
        </div>
      </div>
    </div>
  );
};

export default AnalyticsChart;
