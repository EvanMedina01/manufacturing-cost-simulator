import axios from 'axios';
import type {
  Product,
  BOMItem,
  WorkCenter,
  Operation,
  Routing,
  ShiftSchedule,
  Scenario,
} from '../types';

const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';
const API_VERSION = '/api/v1';

const api = axios.create({
  baseURL: `${API_BASE_URL}${API_VERSION}`,
  headers: {
    'Content-Type': 'application/json',
  },
});

export const productsApi = {
  getAll: () => api.get<Product[]>('/products'),
  getById: (id: number) => api.get<Product>(`/products/${id}`),
  create: (data: Omit<Product, 'id' | 'created_at' | 'updated_at'>) =>
    api.post<Product>('/products', data),
  update: (id: number, data: Partial<Product>) =>
    api.put<Product>(`/products/${id}`, data),
  delete: (id: number) => api.delete(`/products/${id}`),
};

export const bomItemsApi = {
  getAll: (productId?: number) =>
    api.get<BOMItem[]>('/bom-items', { params: { product_id: productId } }),
  getById: (id: number) => api.get<BOMItem>(`/bom-items/${id}`),
  create: (data: Omit<BOMItem, 'id'>) => api.post<BOMItem>('/bom-items', data),
  update: (id: number, data: Partial<BOMItem>) =>
    api.put<BOMItem>(`/bom-items/${id}`, data),
  delete: (id: number) => api.delete(`/bom-items/${id}`),
};

export const workCentersApi = {
  getAll: () => api.get<WorkCenter[]>('/work-centers'),
  getById: (id: number) => api.get<WorkCenter>(`/work-centers/${id}`),
  create: (data: Omit<WorkCenter, 'id' | 'created_at' | 'updated_at'>) =>
    api.post<WorkCenter>('/work-centers', data),
  update: (id: number, data: Partial<WorkCenter>) =>
    api.put<WorkCenter>(`/work-centers/${id}`, data),
  delete: (id: number) => api.delete(`/work-centers/${id}`),
};

export const operationsApi = {
  getAll: () => api.get<Operation[]>('/operations'),
  getById: (id: number) => api.get<Operation>(`/operations/${id}`),
  create: (data: Omit<Operation, 'id'>) => api.post<Operation>('/operations', data),
  update: (id: number, data: Partial<Operation>) =>
    api.put<Operation>(`/operations/${id}`, data),
  delete: (id: number) => api.delete(`/operations/${id}`),
};

export const routingsApi = {
  getAll: (productId?: number) =>
    api.get<Routing[]>('/routings', { params: { product_id: productId } }),
  getById: (id: number) => api.get<Routing>(`/routings/${id}`),
  create: (data: Omit<Routing, 'id'>) => api.post<Routing>('/routings', data),
  update: (id: number, data: Partial<Routing>) =>
    api.put<Routing>(`/routings/${id}`, data),
  delete: (id: number) => api.delete(`/routings/${id}`),
};

export const shiftSchedulesApi = {
  getAll: () => api.get<ShiftSchedule[]>('/shift-schedules'),
  getById: (id: number) => api.get<ShiftSchedule>(`/shift-schedules/${id}`),
  create: (data: Omit<ShiftSchedule, 'id' | 'created_at' | 'updated_at'>) =>
    api.post<ShiftSchedule>('/shift-schedules', data),
  update: (id: number, data: Partial<ShiftSchedule>) =>
    api.put<ShiftSchedule>(`/shift-schedules/${id}`, data),
  delete: (id: number) => api.delete(`/shift-schedules/${id}`),
};

export const scenariosApi = {
  getAll: (productId?: number) =>
    api.get<Scenario[]>('/scenarios', { params: { product_id: productId } }),
  getById: (id: number) => api.get<Scenario>(`/scenarios/${id}`),
  create: (data: Omit<Scenario, 'id' | 'created_at' | 'updated_at' | 'results'>) =>
    api.post<Scenario>('/scenarios', data),
  update: (id: number, data: Partial<Scenario>) =>
    api.put<Scenario>(`/scenarios/${id}`, data),
  delete: (id: number) => api.delete(`/scenarios/${id}`),
  simulate: (id: number) => api.post<Scenario>(`/scenarios/${id}/simulate`),
};

export default api;
