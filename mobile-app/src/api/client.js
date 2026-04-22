import axios from 'axios';
import AsyncStorage from '@react-native-async-storage/async-storage';

const API_BASE_URL = 'http://localhost:8000'; // Port 8000 is used to avoid Windows system conflicts

const apiClient = axios.create({
  baseURL: API_BASE_URL,
  timeout: 10000,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Request Interceptor: Add JWT and Tenant-ID
apiClient.interceptors.request.use(
  async (config) => {
    const token = await AsyncStorage.getItem('userToken');
    const tenantId = await AsyncStorage.getItem('tenantId');
    
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    
    if (tenantId) {
      config.headers['X-Tenant-ID'] = tenantId;
    }
    
    return config;
  },
  (error) => Promise.reject(error)
);

// Auth Specific API
export const AuthAPI = {
  login: async (username, password) => {
    // OAuth2 requires x-www-form-urlencoded
    const formData = new URLSearchParams();
    formData.append('username', username);
    formData.append('password', password);
    
    return apiClient.post('/api/v1/auth/login', formData, {
      headers: { 'Content-Type': 'application/x-www-form-urlencoded' }
    });
  },
  register: (data) => apiClient.post('/api/v1/auth/register', data),
  getMe: () => apiClient.get('/api/v1/auth/me'),
};

export const SalesAPI = {
  getSales: () => apiClient.get('/api/v1/sales'),
  createSale: (data) => apiClient.post('/api/v1/sales/checkout', data),
};

export const CatalogAPI = {
  listProducts: () => apiClient.get('/api/v1/catalog/products'),
  searchByBarcode: (code) => apiClient.get(`/api/v1/catalog/products/barcode/${code}`),
};

export const FinanceAPI = {
  getStats: () => apiClient.get('/api/v1/reporting/dashboard/summary'), // Proxying to reporting for now
  getExpenses: () => apiClient.get('/api/v1/expenses'),
};

export default apiClient;
