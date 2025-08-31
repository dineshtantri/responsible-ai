import axios from 'axios';
import { User, Course, Lesson, UserProgress, DashboardData } from '../types';

const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:3001/api';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

api.interceptors.request.use((config) => {
  const token = localStorage.getItem('token');
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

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

export const authAPI = {
  register: async (userData: {
    email: string;
    password: string;
    firstName: string;
    lastName: string;
    role?: string;
  }) => {
    const response = await api.post('/auth/register', userData);
    return response.data;
  },

  login: async (email: string, password: string) => {
    const response = await api.post('/auth/login', { email, password });
    return response.data;
  },

  verifyToken: async () => {
    const response = await api.get('/auth/verify');
    return response.data;
  },
};

export const courseAPI = {
  getAllCourses: async (): Promise<Course[]> => {
    const response = await api.get('/courses');
    return response.data;
  },

  getCourse: async (courseId: string): Promise<Course> => {
    const response = await api.get(`/courses/${courseId}`);
    return response.data;
  },

  getLesson: async (courseId: string, lessonId: string): Promise<Lesson> => {
    const response = await api.get(`/courses/${courseId}/lessons/${lessonId}`);
    return response.data;
  },

  createCourse: async (courseData: Partial<Course>) => {
    const response = await api.post('/courses', courseData);
    return response.data;
  },

  createLesson: async (courseId: string, lessonData: Partial<Lesson>) => {
    const response = await api.post(`/courses/${courseId}/lessons`, lessonData);
    return response.data;
  },
};

export const progressAPI = {
  getUserProgress: async (): Promise<UserProgress[]> => {
    const response = await api.get('/progress');
    return response.data;
  },

  getCourseProgress: async (courseId: string): Promise<UserProgress[]> => {
    const response = await api.get(`/progress/course/${courseId}`);
    return response.data;
  },

  updateProgress: async (progressData: {
    courseId: string;
    lessonId: string;
    status: string;
    completionPercentage: number;
  }) => {
    const response = await api.post('/progress/update', progressData);
    return response.data;
  },

  getAnalytics: async () => {
    const response = await api.get('/progress/analytics');
    return response.data;
  },
};

export const userAPI = {
  getProfile: async (): Promise<User> => {
    const response = await api.get('/users/profile');
    return response.data;
  },

  updateProfile: async (profileData: { firstName: string; lastName: string }) => {
    const response = await api.put('/users/profile', profileData);
    return response.data;
  },

  getDashboard: async (): Promise<DashboardData> => {
    const response = await api.get('/users/dashboard');
    return response.data;
  },
};

export default api;