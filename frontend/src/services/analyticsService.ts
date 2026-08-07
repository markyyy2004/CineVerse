import { apiClient } from './apiClient';
import { AnalyticsSummary, ApiResponse } from '../types';
import { mockAnalyticsSummary } from './mockData';

export const analyticsService = {
  async getDashboardAnalytics(): Promise<ApiResponse<AnalyticsSummary>> {
    try {
      const res = await apiClient.get<ApiResponse<AnalyticsSummary>>('/analytics/dashboard');
      return res.data;
    } catch {
      return {
        status: 'success',
        data: mockAnalyticsSummary,
        message: 'Dashboard analytics retrieved (Mock mode)',
      };
    }
  },

  async getUserAnalytics(): Promise<ApiResponse<{ total_users: number; active_percentage: number }>> {
    try {
      const res = await apiClient.get<ApiResponse<{ total_users: number; active_percentage: number }>>('/analytics/users');
      return res.data;
    } catch {
      return {
        status: 'success',
        data: {
          total_users: mockAnalyticsSummary.total_users,
          active_percentage: mockAnalyticsSummary.active_users_percentage,
        },
        message: 'User analytics retrieved (Mock mode)',
      };
    }
  },

  async getMovieAnalytics(): Promise<ApiResponse<{ total_movies: number; average_rating: number }>> {
    try {
      const res = await apiClient.get<ApiResponse<{ total_movies: number; average_rating: number }>>('/analytics/movies');
      return res.data;
    } catch {
      return {
        status: 'success',
        data: {
          total_movies: mockAnalyticsSummary.total_movies,
          average_rating: mockAnalyticsSummary.average_rating,
        },
        message: 'Movie analytics retrieved (Mock mode)',
      };
    }
  },
};
