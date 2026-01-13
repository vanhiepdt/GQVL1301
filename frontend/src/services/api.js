import axios from 'axios';

const API_BASE_URL = 'http://localhost:8000/api';

// Create axios instance
const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Request interceptor to add token
api.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('token');
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);

// Response interceptor to handle errors
api.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      localStorage.removeItem('token');
      window.location.href = '/login';
    }
    return Promise.reject(error);
  }
);

// Auth API
export const authAPI = {
  login: (username, password) => 
    api.post('/auth/login', { username, password }),
  
  getCurrentUser: () => 
    api.get('/auth/me'),
};

// Contract API
export const contractAPI = {
  list: (params) =>
    api.get('/contracts', { params }),

  get: (id) =>
    api.get(`/contracts/${id}`),

  create: (data) =>
    api.post('/contracts', data),

  update: (id, data) =>
    api.put(`/contracts/${id}`, data),

  delete: (id) =>
    api.delete(`/contracts/${id}`),

  approve: (id) =>
    api.post(`/contracts/${id}/approve`),

  reject: (id) =>
    api.post(`/contracts/${id}/reject`),
};

// Master Data API
export const masterDataAPI = {
  getProvinces: () =>
    api.get('/master-data/provinces'),

  getBranchOffices: (provinceId) =>
    api.get(`/master-data/branch-offices/${provinceId}`),

  getBranchOfficeById: (branchOfficeId) =>
    api.get(`/master-data/branch-office/${branchOfficeId}`),

  getCommunes: (branchOfficeId) =>
    api.get(`/master-data/communes/${branchOfficeId}`),

  getVillages: (communeId) =>
    api.get(`/master-data/villages/${communeId}`),

  getDefaultDates: (villageId) =>
    api.get(`/master-data/default-dates/${villageId}`),

  // Province CRUD
  createProvince: (data) =>
    api.post('/master-data/provinces', data),

  updateProvince: (id, data) =>
    api.put(`/master-data/provinces/${id}`, data),

  deleteProvince: (id) =>
    api.delete(`/master-data/provinces/${id}`),

  // Branch Office CRUD
  createBranchOffice: (data) =>
    api.post('/master-data/branch-offices', data),

  updateBranchOffice: (id, data) =>
    api.put(`/master-data/branch-offices/${id}`, data),

  deleteBranchOffice: (id) =>
    api.delete(`/master-data/branch-offices/${id}`),

  // Commune CRUD
  createCommune: (data) =>
    api.post('/master-data/communes', data),

  updateCommune: (id, data) =>
    api.put(`/master-data/communes/${id}`, data),

  deleteCommune: (id) =>
    api.delete(`/master-data/communes/${id}`),

  // Village CRUD
  createVillage: (data) =>
    api.post('/master-data/villages', data),

  updateVillage: (id, data) =>
    api.put(`/master-data/villages/${id}`, data),

  deleteVillage: (id) =>
    api.delete(`/master-data/villages/${id}`),
};

// Branch Office API
export const branchOfficeAPI = {
  list: () =>
    api.get('/branch-offices'),

  create: (data) =>
    api.post('/branch-offices', data),

  get: (id) =>
    api.get(`/branch-offices/${id}`),
};

// Settings API
export const settingsAPI = {
  getAll: () =>
    api.get('/settings'),

  get: (key) =>
    api.get(`/settings/${key}`),

  update: (key, value) =>
    api.put(`/settings/${key}`, { value }),
};

// Download API
export const downloadAPI = {
  downloadPDF: (contractId) =>
    api.get(`/downloads/pdf/${contractId}`, { responseType: 'blob' }),

  downloadDOCX: (contractId) =>
    api.get(`/downloads/docx/${contractId}`, { responseType: 'blob' }),
};

export default api;

