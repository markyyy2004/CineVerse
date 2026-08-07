import { apiClient } from './apiClient';
import { UniversalSearchResults, ApiResponse, Movie, User, Actor, Director, Community } from '../types';
import { mockMovies, mockUsers, mockActors, mockDirectors, mockCommunities } from './mockData';

export const searchService = {
  async universalSearch(query: string, limit: number = 10): Promise<ApiResponse<UniversalSearchResults>> {
    try {
      const res = await apiClient.get<ApiResponse<UniversalSearchResults>>('/search', { params: { query, limit } });
      return res.data;
    } catch {
      const q = query.toLowerCase();
      const movies = mockMovies.filter((m) => m.title.toLowerCase().includes(q) || m.genre.toLowerCase().includes(q));
      const users = mockUsers.filter((u) => u.username.toLowerCase().includes(q) || u.full_name.toLowerCase().includes(q));
      const actors = mockActors.filter((a) => a.name.toLowerCase().includes(q));
      const directors = mockDirectors.filter((d) => d.name.toLowerCase().includes(q));
      const communities = mockCommunities.filter((c) => c.name.toLowerCase().includes(q) || c.category?.toLowerCase().includes(q));

      return {
        status: 'success',
        data: {
          movies: movies.slice(0, limit),
          users: users.slice(0, limit),
          actors: actors.slice(0, limit),
          directors: directors.slice(0, limit),
          communities: communities.slice(0, limit),
        },
        message: `Search results for '${query}' (Mock mode)`,
      };
    }
  },

  async searchMovies(query: string, limit: number = 10): Promise<ApiResponse<Movie[]>> {
    try {
      const res = await apiClient.get<ApiResponse<Movie[]>>('/search/movies', { params: { query, limit } });
      return res.data;
    } catch {
      const q = query.toLowerCase();
      const movies = mockMovies.filter((m) => m.title.toLowerCase().includes(q) || m.genre.toLowerCase().includes(q));
      return { status: 'success', data: movies.slice(0, limit), message: 'Movie search results' };
    }
  },

  async searchUsers(query: string, limit: number = 10): Promise<ApiResponse<User[]>> {
    try {
      const res = await apiClient.get<ApiResponse<User[]>>('/search/users', { params: { query, limit } });
      return res.data;
    } catch {
      const q = query.toLowerCase();
      const users = mockUsers.filter((u) => u.username.toLowerCase().includes(q) || u.full_name.toLowerCase().includes(q));
      return { status: 'success', data: users.slice(0, limit), message: 'User search results' };
    }
  },

  async searchCommunities(query: string, limit: number = 10): Promise<ApiResponse<Community[]>> {
    try {
      const res = await apiClient.get<ApiResponse<Community[]>>('/search/communities', { params: { query, limit } });
      return res.data;
    } catch {
      const q = query.toLowerCase();
      const comms = mockCommunities.filter((c) => c.name.toLowerCase().includes(q));
      return { status: 'success', data: comms.slice(0, limit), message: 'Community search results' };
    }
  },
};
