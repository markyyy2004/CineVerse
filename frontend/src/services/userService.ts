import { apiClient } from './apiClient';
import { User, ApiResponse } from '../types';
import { mockUsers } from './mockData';

export const userService = {
  async getUsers(params?: { page?: number; limit?: number }): Promise<ApiResponse<User[]>> {
    try {
      const res = await apiClient.get<ApiResponse<User[]>>('/users', { params });
      return res.data;
    } catch {
      return {
        status: 'success',
        data: mockUsers,
        message: 'Users retrieved (Mock mode)',
        page: params?.page || 1,
        limit: params?.limit || 20,
        total_items: mockUsers.length,
      };
    }
  },

  async getUserById(id: string): Promise<ApiResponse<User>> {
    try {
      const res = await apiClient.get<ApiResponse<User>>(`/users/${id}`);
      return res.data;
    } catch {
      const user = mockUsers.find((u) => u.id === id || u.username === id) || mockUsers[0];
      return {
        status: 'success',
        data: user,
        message: 'User profile retrieved (Mock mode)',
      };
    }
  },

  async updateUser(id: string, payload: Partial<User>): Promise<ApiResponse<User>> {
    try {
      const res = await apiClient.put<ApiResponse<User>>(`/users/${id}`, payload);
      return res.data;
    } catch {
      const existing = mockUsers.find((u) => u.id === id) || mockUsers[0];
      const updated = { ...existing, ...payload };
      return {
        status: 'success',
        data: updated,
        message: 'User profile updated (Mock mode)',
      };
    }
  },

  async getFriends(userId: string): Promise<ApiResponse<{ user_id: string; friends: User[] }>> {
    try {
      const res = await apiClient.get<ApiResponse<{ user_id: string; friends: User[] }>>(`/users/${userId}/friends`);
      return res.data;
    } catch {
      return {
        status: 'success',
        data: { user_id: userId, friends: mockUsers.slice(1) },
        message: 'Friends list retrieved (Mock mode)',
      };
    }
  },

  async addFriend(payload: { user_id: string; friend_id: string }): Promise<ApiResponse<{ user_id: string; friend_id: string }>> {
    try {
      const res = await apiClient.post<ApiResponse<{ user_id: string; friend_id: string }>>('/friendships/add', payload);
      return res.data;
    } catch {
      return {
        status: 'success',
        data: payload,
        message: 'Friend connected (Mock mode)',
      };
    }
  },

  async removeFriend(payload: { user_id: string; friend_id: string }): Promise<ApiResponse<{ user_id: string; friend_id: string }>> {
    try {
      const res = await apiClient.delete<ApiResponse<{ user_id: string; friend_id: string }>>('/friendships/remove', { data: payload });
      return res.data;
    } catch {
      return {
        status: 'success',
        data: payload,
        message: 'Friend removed (Mock mode)',
      };
    }
  },
};
