import axios from 'axios';

const API = axios.create({
    baseURL: '/api', // Proxy handles full URL
    headers: {
        'Content-Type': 'application/json'
    }
});

// Interceptor to add JWT token
API.interceptors.request.use((config) => {
    const token = localStorage.getItem('token');
    if (token) {
        config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
});

export const loginUser = (credentials) => API.post('/auth/login', credentials);
export const uploadVideo = (formData) => API.post('/video/upload', formData, {
    headers: { 'Content-Type': 'multipart/form-data' }
});

export const getAlerts = (params) => API.get('/alerts/', { params });
export const submitFeedback = (id, status) => API.post(`/alerts/${id}/feedback`, { status });
export const getAnalytics = () => API.get('/analytics/summary');
export const getHeatmap = () => API.get('/analytics/heatmap');

export default API;
