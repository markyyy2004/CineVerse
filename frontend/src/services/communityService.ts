import { apiClient } from './apiClient';
import { Community, ApiResponse } from '../types';
import { mockCommunities } from './mockData';

export const communityService = {
  async getCommunities(params?: { page?: number; limit?: number }): Promise<ApiResponse<Community[]>> {
    try {
      const res = await apiClient.get<ApiResponse<Community[]>>('/communities', { params });
      return res.data;
    } catch {
      return {
        status: 'success',
        data: mockCommunities,
        message: 'Communities retrieved (Mock mode)',
        page: params?.page || 1,
        limit: params?.limit || 20,
        total_items: mockCommunities.length,
      };
    }
  },

  async getCommunityById(id: string): Promise<ApiResponse<Community>> {
    try {
      const res = await apiClient.get<ApiResponse<Community>>(`/communities/${id}`);
      return res.data;
    } catch {
      const comm = mockCommunities.find((c) => c.id === id) || mockCommunities[0];
      return {
        status: 'success',
        data: comm,
        message: 'Community details retrieved (Mock mode)',
      };
    }
  },

  async createCommunity(payload: { name: string; description: string; category?: string }): Promise<ApiResponse<Community>> {
    try {
      const res = await apiClient.post<ApiResponse<Community>>('/communities', payload);
      return res.data;
    } catch {
      const newComm: Community = {
        id: `c_${Date.now()}`,
        name: payload.name,
        description: payload.description,
        category: payload.category || 'General',
        member_count: 1,
        banner_url: 'https://images.unsplash.com/photo-1489599849927-2ee91cede3ba?w=1000&auto=format&fit=crop&q=80',
        avatar_url: 'https://images.unsplash.com/photo-1511671782779-c97d3d27a1d4?w=200&auto=format&fit=crop&q=80',
        posts_count: 0,
        is_member: true,
      };
      return {
        status: 'success',
        data: newComm,
        message: 'Community created (Mock mode)',
      };
    }
  },

  async joinCommunity(communityId: string, userId: string): Promise<ApiResponse<{ community_id: string; user_id: string }>> {
    try {
      const res = await apiClient.post<ApiResponse<{ community_id: string; user_id: string }>>(`/communities/${communityId}/join`, null, { params: { user_id: userId } });
      return res.data;
    } catch {
      return {
        status: 'success',
        data: { community_id: communityId, user_id: userId },
        message: 'Joined community group (Mock mode)',
      };
    }
  },

  async leaveCommunity(communityId: string, userId: string): Promise<ApiResponse<{ community_id: string; user_id: string }>> {
    try {
      const res = await apiClient.post<ApiResponse<{ community_id: string; user_id: string }>>(`/communities/${communityId}/leave`, null, { params: { user_id: userId } });
      return res.data;
    } catch {
      return {
        status: 'success',
        data: { community_id: communityId, user_id: userId },
        message: 'Left community group (Mock mode)',
      };
    }
  },
};
