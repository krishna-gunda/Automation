import axios from 'axios'

const api = axios.create({
  baseURL: import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000',
  timeout: 10000,
})

export const health = () => api.get('/api/health')
export const getLeads = () => api.get('/api/leads')
export const createLead = (payload) => api.post('/api/leads', payload)
export const getTasks = () => api.get('/api/tasks')
export const createTask = (payload) => api.post('/api/tasks', payload)
export const getEmails = () => api.get('/api/emails/integration/unread')
export const getMeetings = () => api.get('/api/meetings')
export const getApprovals = () => api.get('/api/approvals')
export const decideApproval = (id, payload) => api.post(`/api/approvals/${id}/decision`, payload)
export const executeApproval = (id) => api.post(`/api/approvals/${id}/execute`)
export const getExecutionHistory = () => api.get('/api/execution-history')
export const getIntegrations = () => api.get('/api/integrations')
export const configureIntegration = (payload) => api.post('/api/integrations', payload)
export const chatWithAgent = (message) => api.post('/api/agent/chat', { message })
export const getFollowUpLeads = () => api.get('/api/leads/follow-up')
export const getDailyReport = () => api.get('/api/reports/daily')

