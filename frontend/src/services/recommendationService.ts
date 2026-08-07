import { apiClient } from './apiClient';
import { MovieRecommendation, FriendRecommendation, CommunityRecommendation, ApiResponse } from '../types';
import { mockMovies, mockUsers, mockCommunities } from './mockData';

export const recommendationService = {
  async getMovieRecommendations(userId: string, limit: number = 10): Promise<ApiResponse<MovieRecommendation[]>> {
    try {
      const res = await apiClient.get<ApiResponse<MovieRecommendation[]>>(`/recommendations/movies/${userId}`, { params: { limit } });
      return res.data;
    } catch {
      const recs: MovieRecommendation[] = [
        {
          movie_id: mockMovies[0].id,
          movie: mockMovies[0],
          score: 0.98,
          reason: 'Matches your high preference for Christopher Nolan sci-fi masterpieces.',
        },
        {
          movie_id: mockMovies[1].id,
          movie: mockMovies[1],
          score: 0.95,
          reason: 'Popular among users who rated Interstellar 5 stars.',
        },
        {
          movie_id: mockMovies[3].id,
          movie: mockMovies[3],
          score: 0.92,
          reason: 'Directed by Denis Villeneuve and features neo-noir cyberpunk aesthetics.',
        },
      ];
      return {
        status: 'success',
        data: recs.slice(0, limit),
        message: 'Movie recommendations retrieved (Mock mode)',
      };
    }
  },

  async getFriendRecommendations(userId: string, limit: number = 10): Promise<ApiResponse<FriendRecommendation[]>> {
    try {
      const res = await apiClient.get<ApiResponse<FriendRecommendation[]>>(`/recommendations/friends/${userId}`, { params: { limit } });
      return res.data;
    } catch {
      const recs: FriendRecommendation[] = [
        {
          user_id: mockUsers[1].id,
          user: mockUsers[1],
          mutual_friends: 4,
          reason: 'Shares 85% taste overlap in Sci-Fi and Action genres.',
        },
        {
          user_id: mockUsers[2].id,
          user: mockUsers[2],
          mutual_friends: 3,
          reason: 'Active member in 70mm IMAX Enthusiasts community.',
        },
        {
          user_id: mockUsers[3].id,
          user: mockUsers[3],
          mutual_friends: 6,
          reason: 'Followed by 6 of your existing friends.',
        },
      ];
      return {
        status: 'success',
        data: recs.slice(0, limit),
        message: 'Friend recommendations retrieved (Mock mode)',
      };
    }
  },

  async getCommunityRecommendations(userId: string, limit: number = 10): Promise<ApiResponse<CommunityRecommendation[]>> {
    try {
      const res = await apiClient.get<ApiResponse<CommunityRecommendation[]>>(`/recommendations/communities/${userId}`, { params: { limit } });
      return res.data;
    } catch {
      const recs: CommunityRecommendation[] = [
        {
          community_id: mockCommunities[0].id,
          community: mockCommunities[0],
          reason: '92% member match based on Christopher Nolan films in your watchlist.',
        },
        {
          community_id: mockCommunities[1].id,
          community: mockCommunities[1],
          reason: 'Trending group discussing upcoming 2024 sci-fi releases.',
        },
      ];
      return {
        status: 'success',
        data: recs.slice(0, limit),
        message: 'Community recommendations retrieved (Mock mode)',
      };
    }
  },
};
