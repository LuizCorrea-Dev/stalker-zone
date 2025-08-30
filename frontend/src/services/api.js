import axios from 'axios';

const API_BASE = process.env.REACT_APP_BACKEND_URL + '/api';

// Create axios instance with default config
const api = axios.create({
  baseURL: API_BASE,
  timeout: 10000,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Request interceptor for logging
api.interceptors.request.use(
  (config) => {
    console.log(`🌐 API Request: ${config.method?.toUpperCase()} ${config.url}`);
    return config;
  },
  (error) => {
    console.error('API Request Error:', error);
    return Promise.reject(error);
  }
);

// Response interceptor for error handling
api.interceptors.response.use(
  (response) => {
    console.log(`✅ API Response: ${response.status} ${response.config.url}`);
    return response;
  },
  (error) => {
    console.error('API Response Error:', error.response?.data || error.message);
    return Promise.reject(error);
  }
);

// Rules Service
export const rulesService = {
  getRules: () => api.get('/rules'),
  updateRules: (rulesData) => api.put('/rules', rulesData),
  createRules: (rulesData) => api.post('/rules', rulesData),
};

// Lore Service
export const loreService = {
  getLore: () => api.get('/lore'),
  getChapter: (chapterId) => api.get(`/lore/${chapterId}`),
  createChapter: (chapterData) => api.post('/lore', chapterData),
  updateChapter: (chapterId, chapterData) => api.put(`/lore/${chapterId}`, chapterData),
  deleteChapter: (chapterId) => api.delete(`/lore/${chapterId}`),
};

// Tips Service  
export const tipsService = {
  getTips: (params = {}) => api.get('/tips', { params }),
  getTip: (tipId) => api.get(`/tips/${tipId}`),
  getCategories: () => api.get('/tips/categories'),
  createTip: (tipData) => api.post('/tips', tipData),
  updateTip: (tipId, tipData) => api.put(`/tips/${tipId}`, tipData),
  deleteTip: (tipId) => api.delete(`/tips/${tipId}`),
};

// Community Service
export const communityService = {
  getStats: () => api.get('/community/stats'),
  updateStats: (statsData) => api.put('/community/stats', statsData),
  getPosts: (limit = 10) => api.get('/community/posts', { params: { limit } }),
  getPost: (postId) => api.get(`/community/posts/${postId}`),
  createPost: (postData) => api.post('/community/posts', postData),
  addReply: (postId) => api.put(`/community/posts/${postId}/reply`),
  deletePost: (postId) => api.delete(`/community/posts/${postId}`),
};

// Health Service
export const healthService = {
  checkHealth: () => api.get('/health'),
};

export default api;