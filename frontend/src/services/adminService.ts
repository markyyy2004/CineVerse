import { apiClient } from './apiClient';
import { Movie, User, Review, Community, ApiResponse } from '../types';

export interface AdminDashboardData {
  analytics: {
    total_users: number;
    active_users: number;
    total_movies: number;
    total_ratings: number;
    total_reviews: number;
    total_communities: number;
    total_watchlists: number;
    average_rating: number;
  };
  recent_logs: any[];
}

export interface AdminMoviePayload {
  title: string;
  original_title?: string;
  overview?: string;
  synopsis?: string;
  release_year?: number;
  release_date?: string;
  duration_minutes?: number;
  runtime?: number;
  poster_url?: string;
  backdrop_url?: string;
  director?: string;
  director_id?: string;
  studio_id?: string;
  country_id?: string;
  language_id?: string;
  genres?: string[];
  actors?: string[];
  imdb_rating?: number;
  imdb_vote_count?: number;
  imdb_url?: string;
  youtube_trailer_url?: string;
  popularity?: number;
  featured?: boolean;
  trending?: boolean;
  is_active?: boolean;
}

export const adminService = {
  getDashboard: async (): Promise<ApiResponse<AdminDashboardData>> => {
    const res = await apiClient.get<ApiResponse<AdminDashboardData>>('/admin/dashboard');
    return res.data;
  },

  getMovies: async (params?: {
    page?: number;
    limit?: number;
    search?: string;
    featured?: boolean;
    trending?: boolean;
  }): Promise<ApiResponse<Movie[]>> => {
    const res = await apiClient.get<ApiResponse<Movie[]>>('/admin/movies', { params });
    return res.data;
  },

  createMovie: async (payload: AdminMoviePayload): Promise<ApiResponse<Movie>> => {
    const res = await apiClient.post<ApiResponse<Movie>>('/admin/movies', payload);
    return res.data;
  },

  getMovieById: async (id: string): Promise<ApiResponse<Movie>> => {
    const res = await apiClient.get<ApiResponse<Movie>>(`/admin/movies/${id}`);
    return res.data;
  },

  updateMovie: async (id: string, payload: Partial<AdminMoviePayload>): Promise<ApiResponse<Movie>> => {
    const res = await apiClient.put<ApiResponse<Movie>>(`/admin/movies/${id}`, payload);
    return res.data;
  },

  deleteMovie: async (id: string, hardDelete: boolean = false): Promise<ApiResponse<{ id: string }>> => {
    const res = await apiClient.delete<ApiResponse<{ id: string }>>(`/admin/movies/${id}`, {
      params: { hard_delete: hardDelete },
    });
    return res.data;
  },

  getUsers: async (params?: {
    page?: number;
    limit?: number;
    search?: string;
    role?: string;
  }): Promise<ApiResponse<User[]>> => {
    const res = await apiClient.get<ApiResponse<User[]>>('/admin/users', { params });
    return res.data;
  },

  updateUserStatus: async (userId: string, isActive: boolean): Promise<ApiResponse<any>> => {
    const res = await apiClient.put<ApiResponse<any>>(`/admin/users/${userId}/status`, null, {
      params: { is_active: isActive },
    });
    return res.data;
  },

  getReviews: async (params?: { page?: number; limit?: number }): Promise<ApiResponse<Review[]>> => {
    const res = await apiClient.get<ApiResponse<Review[]>>('/admin/reviews', { params });
    return res.data;
  },

  deleteReview: async (reviewId: string): Promise<ApiResponse<any>> => {
    const res = await apiClient.delete<ApiResponse<any>>(`/admin/reviews/${reviewId}`);
    return res.data;
  },

  getCommunities: async (params?: { page?: number; limit?: number }): Promise<ApiResponse<Community[]>> => {
    const res = await apiClient.get<ApiResponse<Community[]>>('/admin/communities', { params });
    return res.data;
  },

  getReports: async (): Promise<ApiResponse<any[]>> => {
    const res = await apiClient.get<ApiResponse<any[]>>('/admin/reports');
    return res.data;
  },

  getAnalytics: async (): Promise<ApiResponse<any>> => {
    const res = await apiClient.get<ApiResponse<any>>('/admin/analytics');
    return res.data;
  },

  getLogs: async (params?: { limit?: number; offset?: number }): Promise<ApiResponse<any[]>> => {
    const res = await apiClient.get<ApiResponse<any[]>>('/admin/logs', { params });
    return res.data;
  },
};
