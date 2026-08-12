import { create } from 'zustand';
import { User, AuthTokens, UserLoginPayload, UserRegisterPayload } from '../types';
import { authService } from '../services/authService';
import { storage } from '../utils/storage';

interface AuthState {
  user: User | null;
  tokens: AuthTokens | null;
  isAuthenticated: boolean;
  isLoading: boolean;
  error: string | null;

  login: (payload: UserLoginPayload) => Promise<boolean>;
  register: (payload: UserRegisterPayload) => Promise<boolean>;
  logout: () => void;
  checkAuth: () => Promise<void>;
  updateProfileState: (updatedUser: Partial<User>) => void;
}

export const useAuthStore = create<AuthState>((set, get) => ({
  user: storage.getUser<User>(),
  tokens: storage.getToken()
    ? {
        access_token: storage.getToken()!,
        refresh_token: storage.getRefreshToken() || '',
        token_type: 'bearer',
      }
    : null,
  isAuthenticated: !!storage.getToken(),
  isLoading: false,
  error: null,

  login: async (payload: UserLoginPayload) => {
    set({ isLoading: true, error: null });
    try {
      const res = await authService.login(payload);
      if ((res.status === 'success' || res.success) && res.data) {
        const { access_token, refresh_token, token_type, user } = res.data;
        storage.setToken(access_token);
        if (refresh_token) storage.setRefreshToken(refresh_token);
        storage.setUser(user);

        set({
          user,
          tokens: { access_token, refresh_token, token_type },
          isAuthenticated: true,
          isLoading: false,
        });
        return true;
      }
      set({ isLoading: false, error: res.message || 'Login failed' });
      return false;
    } catch (err: any) {
      set({ isLoading: false, error: err?.message || 'Login failed' });
      return false;
    }
  },

  register: async (payload: UserRegisterPayload) => {
    set({ isLoading: true, error: null });
    try {
      const res = await authService.register(payload);
      if ((res.status === 'success' || res.success) && res.data) {
        // Auto-login or set user
        const loginResult = await get().login({ username: payload.username, password: payload.password });
        return loginResult;
      }
      set({ isLoading: false, error: res.message || 'Registration failed' });
      return false;
    } catch (err: any) {
      set({ isLoading: false, error: err?.message || 'Registration failed' });
      return false;
    }
  },

  logout: () => {
    storage.clearAll();
    set({ user: null, tokens: null, isAuthenticated: false, error: null });
  },

  checkAuth: async () => {
    const token = storage.getToken();
    if (!token) {
      set({ isAuthenticated: false, user: null });
      return;
    }
    try {
      const res = await authService.getMe();
      if ((res.status === 'success' || res.success) && res.data) {
        storage.setUser(res.data);
        set({ user: res.data, isAuthenticated: true });
      }
    } catch {
      // Keep existing stored user if offline
      const storedUser = storage.getUser<User>();
      if (storedUser) {
        set({ user: storedUser, isAuthenticated: true });
      } else {
        get().logout();
      }
    }
  },

  updateProfileState: (updatedUser: Partial<User>) => {
    const current = get().user;
    if (current) {
      const merged = { ...current, ...updatedUser };
      storage.setUser(merged);
      set({ user: merged });
    }
  },
}));
