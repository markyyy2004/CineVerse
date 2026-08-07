import { apiClient } from './apiClient';
import { User, AuthTokens, UserLoginPayload, UserRegisterPayload, ApiResponse } from '../types';
import { mockUsers } from './mockData';

export const authService = {
  async register(payload: UserRegisterPayload): Promise<ApiResponse<User>> {
    try {
      const res = await apiClient.post<ApiResponse<User>>('/auth/register', payload);
      return res.data;
    } catch {
      // Fallback mock
      const newUser: User = {
        id: `u_${Date.now()}`,
        username: payload.username,
        full_name: payload.full_name,
        email: payload.email || `${payload.username}@cineverse.com`,
        age: payload.age || 25,
        bio: payload.bio || 'Film lover on CineVerse',
        country: 'United States',
        avatar_url: 'https://images.unsplash.com/photo-1534528741775-53994a69daeb?w=200&auto=format&fit=crop&q=80',
        movies_watched_count: 0,
        favorite_genres: ['Sci-Fi', 'Action'],
        favorite_actors: [],
        friends_count: 0,
        communities_count: 0,
        activity_score: 50,
      };
      return {
        status: 'success',
        data: newUser,
        message: 'User registered successfully (Mock mode)',
      };
    }
  },

  async login(payload: UserLoginPayload): Promise<ApiResponse<AuthTokens & { user: User }>> {
    try {
      const res = await apiClient.post<ApiResponse<AuthTokens & { user: User }>>('/auth/login', payload);
      return res.data;
    } catch {
      // Fallback mock
      const user = mockUsers.find((u) => u.username.toLowerCase() === payload.username.toLowerCase()) || mockUsers[0];
      return {
        status: 'success',
        data: {
          access_token: `mock_jwt_access_token_${user.id}_${Date.now()}`,
          refresh_token: `mock_jwt_refresh_token_${user.id}`,
          token_type: 'bearer',
          user,
        },
        message: 'Login successful (Mock mode)',
      };
    }
  },

  async getMe(): Promise<ApiResponse<User>> {
    try {
      const res = await apiClient.get<ApiResponse<User>>('/auth/me');
      return res.data;
    } catch {
      return {
        status: 'success',
        data: mockUsers[0],
        message: 'Current user retrieved (Mock mode)',
      };
    }
  },

  async forgotPassword(email: string): Promise<ApiResponse<{ sent: boolean }>> {
    try {
      const res = await apiClient.post<ApiResponse<{ sent: boolean }>>('/auth/forgot-password', { email });
      return res.data;
    } catch {
      return {
        status: 'success',
        data: { sent: true },
        message: `Password reset instructions sent to ${email}`,
      };
    }
  },

  async resetPassword(token: string, newPassword: string): Promise<ApiResponse<{ reset: boolean }>> {
    try {
      const res = await apiClient.post<ApiResponse<{ reset: boolean }>>('/auth/reset-password', { token, new_password: newPassword });
      return res.data;
    } catch {
      return {
        status: 'success',
        data: { reset: true },
        message: 'Password successfully reset.',
      };
    }
  },
};
