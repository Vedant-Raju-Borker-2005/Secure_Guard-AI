import axios from 'axios';

export const api = axios.create({
  baseURL: import.meta.env.VITE_API_URL || 'http://localhost:8000',
  headers: {
    'Content-Type': 'application/json',
  },
});

// Add mock auth token for dev
api.interceptors.request.use((config) => {
  config.headers.Authorization = `Bearer mock-token`;
  return config;
});
