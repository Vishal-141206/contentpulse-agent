import axios from 'axios'

const API_BASE = import.meta.env.VITE_API_URL || 'http://localhost:8000'

const api = axios.create({
  baseURL: API_BASE,
  timeout: 30000,
  headers: {
    'Content-Type': 'application/json',
  },
})

// API endpoints
export const endpoints = {
  // Agent
  agentRun: () => api.post('/agent/run'),

  // Dashboard
  getDashboard: () => api.get('/dashboard'),

  // Segments
  getSegments: () => api.get('/segments'),

  // Report
  generateReport: () => api.post('/report'),
  exportReportJson: () => api.post('/report/export/json'),
  exportReportHtml: () => api.post('/report/export/html'),

  // Chat
  chat: (question) => api.post('/chat', { question }),
  chatHealth: () => api.post('/chat/health'),

  // Health
  health: () => api.get('/health'),
  config: () => api.get('/config'),
}

export default api
