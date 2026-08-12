import { create } from 'zustand';
import { Community } from '../types';
import { communityService } from '../services/communityService';

interface CommunityState {
  communities: Community[];
  selectedCommunity: Community | null;
  isLoading: boolean;
  error: string | null;

  fetchCommunities: () => Promise<void>;
  fetchCommunityById: (id: string) => Promise<void>;
  createCommunity: (payload: { name: string; description: string; category?: string }) => Promise<boolean>;
  joinCommunity: (communityId: string, userId: string) => Promise<boolean>;
  leaveCommunity: (communityId: string, userId: string) => Promise<boolean>;
}

export const useCommunityStore = create<CommunityState>((set, get) => ({
  communities: [],
  selectedCommunity: null,
  isLoading: false,
  error: null,

  fetchCommunities: async () => {
    set({ isLoading: true, error: null });
    try {
      const res = await communityService.getCommunities();
      if (res.status === 'success' || res.success) {
        set({ communities: res.data, isLoading: false });
      }
    } catch (err: any) {
      set({ isLoading: false, error: err?.message || 'Failed to fetch communities' });
    }
  },

  fetchCommunityById: async (id: string) => {
    set({ isLoading: true, error: null });
    try {
      const res = await communityService.getCommunityById(id);
      if (res.status === 'success' || res.success) {
        set({ selectedCommunity: res.data, isLoading: false });
      }
    } catch (err: any) {
      set({ isLoading: false, error: err?.message || 'Community not found' });
    }
  },

  createCommunity: async (payload) => {
    try {
      const res = await communityService.createCommunity(payload);
      if ((res.status === 'success' || res.success) && res.data) {
        set({ communities: [res.data, ...get().communities] });
        return true;
      }
      return false;
    } catch {
      return false;
    }
  },

  joinCommunity: async (communityId: string, userId: string) => {
    try {
      const res = await communityService.joinCommunity(communityId, userId);
      if (res.status === 'success' || res.success) {
        set({
          communities: get().communities.map((c) => (c.id === communityId ? { ...c, is_member: true, member_count: c.member_count + 1 } : c)),
          selectedCommunity:
            get().selectedCommunity?.id === communityId
              ? { ...get().selectedCommunity!, is_member: true, member_count: get().selectedCommunity!.member_count + 1 }
              : get().selectedCommunity,
        });
        return true;
      }
      return false;
    } catch {
      return false;
    }
  },

  leaveCommunity: async (communityId: string, userId: string) => {
    try {
      const res = await communityService.leaveCommunity(communityId, userId);
      if (res.status === 'success' || res.success) {
        set({
          communities: get().communities.map((c) => (c.id === communityId ? { ...c, is_member: false, member_count: Math.max(1, c.member_count - 1) } : c)),
          selectedCommunity:
            get().selectedCommunity?.id === communityId
              ? { ...get().selectedCommunity!, is_member: false, member_count: Math.max(1, get().selectedCommunity!.member_count - 1) }
              : get().selectedCommunity,
        });
        return true;
      }
      return false;
    } catch {
      return false;
    }
  },
}));
