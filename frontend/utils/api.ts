import axios from 'axios';

const API_BASE = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';

const api = axios.create({
  baseURL: `${API_BASE}/api/v1`,
  headers: {
    'Content-Type': 'application/json',
  },
  timeout: 15000,
});

// Request interceptor
api.interceptors.request.use((config: any) => {
  const token = typeof window !== 'undefined' ? localStorage.getItem('token') : null;
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

// Response interceptor
api.interceptors.response.use(
  (response: any) => response,
  (error: any) => {
    if (error.response?.status === 401) {
      if (typeof window !== 'undefined') {
        localStorage.removeItem('token');
      }
    }
    return Promise.reject(error);
  }
);

// Patient API
export const patientAPI = {
  getAll: (skip = 0, limit = 50) => api.get(`/patients?skip=${skip}&limit=${limit}`),
  getById: (id: string) => api.get(`/patients/${id}`),
  create: (data: any) => api.post('/patients', data),
  update: (id: string, data: any) => api.put(`/patients/${id}`, data),
  search: (query: string) => api.get(`/patients/search?q=${query}`),
};

// Vitals API
export const vitalsAPI = {
  getByPatient: (patientId: string, limit = 20) =>
    api.get(`/vitals/${patientId}?limit=${limit}`),
  record: (data: any) => api.post('/vitals', data),
  getLatest: (patientId: string) => api.get(`/vitals/${patientId}/latest`),
  getTrends: (patientId: string, hours = 24) =>
    api.get(`/vitals/${patientId}/trends?hours=${hours}`),
};

// Medications API
export const medicationAPI = {
  getByPatient: (patientId: string) => api.get(`/medications/${patientId}`),
  prescribe: (data: any) => api.post('/medications', data),
  safetyCheck: (data: any) => api.post('/medications/safety-check', data),
  checkInteractions: (medications: string[]) =>
    api.post('/medications/check-interactions', { medications }),
  updateStatus: (id: string, status: string) =>
    api.put(`/medications/${id}/status`, { status }),
};

// Labs API
export const labsAPI = {
  getByPatient: (patientId: string, limit = 20) =>
    api.get(`/labs/${patientId}?limit=${limit}`),
  record: (data: any) => api.post('/labs', data),
  getLatest: (patientId: string) => api.get(`/labs/${patientId}/latest`),
};

// Alerts API
export const alertsAPI = {
  getActive: (limit = 50) => api.get(`/alerts?limit=${limit}`),
  getByPatient: (patientId: string) => api.get(`/alerts/${patientId}`),
  acknowledge: (alertId: string, acknowledgedBy: string) =>
    api.post(`/alerts/${alertId}/acknowledge`, { acknowledged_by: acknowledgedBy }),
  getRecommendations: (patientId: string) =>
    api.get(`/alerts/recommendations/${patientId}`),
  getDashboardStats: () => api.get('/alerts/dashboard/stats'),
};

// Workflow API
export const workflowAPI = {
  getEvents: (limit = 50) => api.get(`/workflow?limit=${limit}`),
  createEvent: (data: any) => api.post('/workflow', data),
  getTimeline: (patientId: string) => api.get(`/workflow/timeline/${patientId}`),
  getMetrics: () => api.get('/workflow/metrics'),
  updateStatus: (eventId: string, status: string) =>
    api.put(`/workflow/${eventId}/status`, { status }),
};

// Dashboard API
export const dashboardAPI = {
  getPatientDashboard: (patientId: string) => api.get(`/dashboard/${patientId}`),
};

// Seed API
export const seedAPI = {
  seedData: (count = 5) => api.post(`/seed?num_patients=${count}`),
};

export default api;
