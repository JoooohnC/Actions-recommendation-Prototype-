import axios from 'axios';

// Use environment variable for API URL, fallback to localhost
const API_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000';

const api = axios.create({
  baseURL: API_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

export const queryConversations = async (query, limit = 10) => {
  const response = await api.post('/api/query', { query, limit });
  return response.data;
};

export const getSampleQueries = async () => {
  const response = await api.get('/api/sample-queries');
  return response.data;
};

export const getStats = async () => {
  const response = await api.get('/api/stats');
  return response.data;
};

export const healthCheck = async () => {
  const response = await api.get('/api/health');
  return response.data;
};

export default api;
