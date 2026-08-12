import { create } from 'zustand';
import { User } from '../types';
import { userService } from '../services/userService';

interface UserState {
  profileUser: User | null;
  friends: User[];
  isLoading: boolean;
  error: string | null;

  fetchProfile: (userId: string) => Promise<void>;
  fetchFriends: (userId: string) => Promise<void>;
  addFriend: (currentUserId: string, targetUserId: string) => Promise<boolean>;
  removeFriend: (currentUserId: string, targetUserId: string) => Promise<boolean>;
}

export const useUserStore = create<UserState>((set, get) => ({
  profileUser: null,
  friends: [],
  isLoading: false,
  error: null,

  fetchProfile: async (userId: string) => {
    set({ isLoading: true, error: null });
    try {
      const res = await userService.getUserById(userId);
      if (res.status === 'success' || res.success) {
        set({ profileUser: res.data, isLoading: false });
      }
    } catch (err: any) {
      set({ isLoading: false, error: err?.message || 'Failed to load user profile' });
    }
  },

  fetchFriends: async (userId: string) => {
    try {
      const res = await userService.getFriends(userId);
      if (res.status === 'success' || res.success) {
        set({ friends: res.data.friends });
      }
    } catch (err: any) {
      console.error(err);
    }
  },

  addFriend: async (currentUserId: string, targetUserId: string) => {
    try {
      const res = await userService.addFriend({ user_id: currentUserId, friend_id: targetUserId });
      if (res.status === 'success' || res.success) {
        get().fetchFriends(currentUserId);
        return true;
      }
      return false;
    } catch {
      return false;
    }
  },

  removeFriend: async (currentUserId: string, targetUserId: string) => {
    try {
      const res = await userService.removeFriend({ user_id: currentUserId, friend_id: targetUserId });
      if (res.status === 'success' || res.success) {
        set({ friends: get().friends.filter((f) => f.id !== targetUserId) });
        return true;
      }
      return false;
    } catch {
      return false;
    }
  },
}));
