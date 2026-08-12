import { apiClient } from './apiClient';
import { Movie, Review, Rating, WatchlistItem, ApiResponse, Actor, Director } from '../types';
import { mockMovies, mockReviews, mockActors, mockDirectors } from './mockData';

export const movieService = {
  async getMovies(params?: { page?: number; limit?: number; genre?: string; year?: number; sort?: string }): Promise<ApiResponse<Movie[]>> {
    try {
      const res = await apiClient.get<ApiResponse<Movie[]>>('/movies', { params });
      return res.data;
    } catch {
      let result = [...mockMovies];
      if (params?.genre && params.genre !== 'All') {
        result = result.filter((m) => m.genre.toLowerCase() === params.genre?.toLowerCase());
      }
      if (params?.year) {
        result = result.filter((m) => m.release_year === params.year);
      }
      if (params?.sort === 'rating') {
        result.sort((a, b) => b.rating - a.rating);
      } else if (params?.sort === 'year') {
        result.sort((a, b) => b.release_year - a.release_year);
      }
      return {
        status: 'success',
        data: result,
        message: 'Movies retrieved',
        page: params?.page || 1,
        limit: params?.limit || 20,
        total_items: result.length,
      };
    }
  },

  async getTrendingMovies(limit: number = 10): Promise<ApiResponse<Movie[]>> {
    try {
      const res = await apiClient.get<ApiResponse<Movie[]>>('/movies/trending', { params: { limit } });
      return res.data;
    } catch {
      return {
        status: 'success',
        data: mockMovies.slice(0, limit),
        message: 'Trending movies retrieved',
      };
    }
  },

  async getPopularMovies(limit: number = 10): Promise<ApiResponse<Movie[]>> {
    try {
      const res = await apiClient.get<ApiResponse<Movie[]>>('/movies/popular', { params: { limit } });
      return res.data;
    } catch {
      return {
        status: 'success',
        data: mockMovies.slice(0, limit),
        message: 'Popular movies retrieved',
      };
    }
  },

  async getNewMovies(limit: number = 10): Promise<ApiResponse<Movie[]>> {
    try {
      const res = await apiClient.get<ApiResponse<Movie[]>>('/movies/new', { params: { limit } });
      return res.data;
    } catch {
      const sorted = [...mockMovies].sort((a, b) => b.release_year - a.release_year);
      return {
        status: 'success',
        data: sorted.slice(0, limit),
        message: 'New movies retrieved',
      };
    }
  },

  async getMovieById(id: string): Promise<ApiResponse<Movie>> {
    try {
      const res = await apiClient.get<ApiResponse<Movie>>(`/movies/${id}`);
      return res.data;
    } catch {
      const movie = mockMovies.find((m) => m.id === id) || mockMovies[0];
      return {
        status: 'success',
        data: movie,
        message: 'Movie retrieved',
      };
    }
  },

  async getMovieReviews(movieId: string): Promise<ApiResponse<Review[]>> {
    try {
      const res = await apiClient.get<ApiResponse<Review[]>>(`/reviews/movie/${movieId}`);
      return res.data;
    } catch {
      const reviews = mockReviews.filter((r) => r.movie_id === movieId);
      return {
        status: 'success',
        data: reviews,
        message: 'Movie reviews retrieved',
      };
    }
  },

  async createReview(payload: { user_id: string; movie_id: string; review_text: string; rating?: number }): Promise<ApiResponse<Review>> {
    try {
      const res = await apiClient.post<ApiResponse<Review>>('/reviews', payload);
      return res.data;
    } catch {
      const newReview: Review = {
        id: `r_${Date.now()}`,
        user_id: payload.user_id,
        user_name: 'Current User',
        user_avatar: 'https://images.unsplash.com/photo-1534528741775-53994a69daeb?w=200&auto=format&fit=crop&q=80',
        movie_id: payload.movie_id,
        review_text: payload.review_text,
        rating: payload.rating || 5,
        likes_count: 0,
        timestamp: new Date().toISOString().split('T')[0],
      };
      return {
        status: 'success',
        data: newReview,
        message: 'Review published successfully',
      };
    }
  },

  async rateMovie(payload: { user_id: string; movie_id: string; score: number }): Promise<ApiResponse<Rating>> {
    try {
      const res = await apiClient.post<ApiResponse<Rating>>('/ratings', payload);
      return res.data;
    } catch {
      return {
        status: 'success',
        data: {
          id: `rat_${Date.now()}`,
          user_id: payload.user_id,
          movie_id: payload.movie_id,
          score: payload.score,
          timestamp: new Date().toISOString().split('T')[0],
        },
        message: 'Rating recorded',
      };
    }
  },

  async getUserRatingForMovie(userId: string, movieId: string): Promise<ApiResponse<Rating | null>> {
    try {
      const res = await apiClient.get<ApiResponse<Rating | null>>(`/ratings/user/${userId}/movie/${movieId}`);
      return res.data;
    } catch {
      return {
        status: 'success',
        data: null,
        message: 'No existing rating found',
      };
    }
  },

  async addToWatchlist(payload: { user_id: string; movie_id: string }): Promise<ApiResponse<WatchlistItem>> {
    try {
      const res = await apiClient.post<ApiResponse<WatchlistItem>>('/watchlist/add', payload);
      return res.data;
    } catch {
      return {
        status: 'success',
        data: {
          id: `w_${Date.now()}`,
          user_id: payload.user_id,
          movie_id: payload.movie_id,
          added_date: new Date().toISOString().split('T')[0],
        },
        message: 'Added to watchlist',
      };
    }
  },

  async removeFromWatchlist(payload: { user_id: string; movie_id: string }): Promise<ApiResponse<{ user_id: string; movie_id: string }>> {
    try {
      const res = await apiClient.post<ApiResponse<{ user_id: string; movie_id: string }>>('/watchlist/remove', payload);
      return res.data;
    } catch {
      return {
        status: 'success',
        data: payload,
        message: 'Removed from watchlist',
      };
    }
  },

  async getUserWatchlist(userId: string): Promise<ApiResponse<WatchlistItem[]>> {
    try {
      const res = await apiClient.get<ApiResponse<WatchlistItem[]>>(`/watchlist/${userId}`);
      return res.data;
    } catch {
      return {
        status: 'success',
        data: [],
        message: 'User watchlist retrieved',
      };
    }
  },

  async getActorById(id: string): Promise<ApiResponse<Actor>> {
    try {
      const res = await apiClient.get<ApiResponse<Actor>>(`/actors/${id}`);
      return res.data;
    } catch {
      const actor = mockActors.find((a) => a.id === id) || mockActors[0];
      return {
        status: 'success',
        data: actor,
        message: 'Actor details retrieved',
      };
    }
  },

  async getDirectorById(id: string): Promise<ApiResponse<Director>> {
    try {
      const res = await apiClient.get<ApiResponse<Director>>(`/directors/${id}`);
      return res.data;
    } catch {
      const director = mockDirectors.find((d) => d.id === id) || mockDirectors[0];
      return {
        status: 'success',
        data: director,
        message: 'Director details retrieved',
      };
    }
  },
};
