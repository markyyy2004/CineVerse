import { create } from 'zustand';
import { MovieRecommendation, FriendRecommendation, CommunityRecommendation } from '../types';
import { recommendationService } from '../services/recommendationService';

interface RecommendationState {
  movieRecs: MovieRecommendation[];
  friendRecs: FriendRecommendation[];
  communityRecs: CommunityRecommendation[];
  isLoading: boolean;
  error: string | null;

  fetchAllRecommendations: (userId: string) => Promise<void>;
}

export const useRecommendationStore = create<RecommendationState>((set) => ({
  movieRecs: [],
  friendRecs: [],
  communityRecs: [],
  isLoading: false,
  error: null,

  fetchAllRecommendations: async (userId: string) => {
    set({ isLoading: true, error: null });
    try {
      const [moviesRes, friendsRes, commsRes] = await Promise.all([
        recommendationService.getMovieRecommendations(userId),
        recommendationService.getFriendRecommendations(userId),
        recommendationService.getCommunityRecommendations(userId),
      ]);

      set({
        movieRecs: moviesRes.data || [],
        friendRecs: friendsRes.data || [],
        communityRecs: commsRes.data || [],
        isLoading: false,
      });
    } catch (err: any) {
      set({ isLoading: false, error: err?.message || 'Failed to load recommendations' });
    }
  },
}));
