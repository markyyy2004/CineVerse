import { create } from 'zustand';
import { Movie, WatchlistItem, Review, Rating } from '../types';
import { movieService } from '../services/movieService';

interface MovieState {
  movies: Movie[];
  trendingMovies: Movie[];
  popularMovies: Movie[];
  selectedMovie: Movie | null;
  userRating: Rating | null;
  watchlist: WatchlistItem[];
  reviews: Review[];
  isLoading: boolean;
  selectedGenre: string;
  sortBy: string;
  error: string | null;

  fetchMovies: (genre?: string, sort?: string) => Promise<void>;
  fetchTrending: () => Promise<void>;
  fetchMovieById: (id: string, userId?: string) => Promise<void>;
  fetchUserRating: (userId: string, movieId: string) => Promise<void>;
  fetchWatchlist: (userId: string) => Promise<void>;
  toggleWatchlist: (userId: string, movieId: string) => Promise<boolean>;
  rateMovie: (userId: string, movieId: string, score: number) => Promise<boolean>;
  addReview: (payload: { user_id: string; movie_id: string; review_text: string; rating?: number }) => Promise<boolean>;
  setGenreFilter: (genre: string) => void;
  setSortBy: (sort: string) => void;
}

export const useMovieStore = create<MovieState>((set, get) => ({
  movies: [],
  trendingMovies: [],
  popularMovies: [],
  selectedMovie: null,
  userRating: null,
  watchlist: [],
  reviews: [],
  isLoading: false,
  selectedGenre: 'All',
  sortBy: 'rating',
  error: null,

  fetchMovies: async (genre, sort) => {
    set({ isLoading: true, error: null });
    try {
      const g = genre ?? get().selectedGenre;
      const s = sort ?? get().sortBy;
      const res = await movieService.getMovies({ genre: g, sort: s });
      if (res.status === 'success' || res.success) {
        const raw = res.data as any;
        const movieList = Array.isArray(raw) ? raw : (raw?.data || []);
        set({ movies: movieList, isLoading: false });
      } else {
        set({ isLoading: false });
      }
    } catch (err: any) {
      set({ isLoading: false, error: err?.message || 'Failed to fetch movies' });
    }
  },

  fetchTrending: async () => {
    try {
      const res = await movieService.getTrendingMovies(8);
      if (res.status === 'success' || res.success) {
        const raw = res.data as any;
        const movieList = Array.isArray(raw) ? raw : (raw?.data || []);
        set({ trendingMovies: movieList });
      }
    } catch (err: any) {
      console.error(err);
    }
  },

  fetchMovieById: async (id: string, userId?: string) => {
    set({ isLoading: true, error: null, userRating: null });
    try {
      const movieRes = await movieService.getMovieById(id);
      const reviewsRes = await movieService.getMovieReviews(id);
      const rawMovie = movieRes.data as any;
      const movieData = rawMovie?.id ? rawMovie : (rawMovie?.data || rawMovie);

      const rawReviews = reviewsRes.data as any;
      const reviewList = Array.isArray(rawReviews) ? rawReviews : (rawReviews?.data || []);

      set({
        selectedMovie: movieData,
        reviews: reviewList,
        isLoading: false,
      });

      if (userId) {
        get().fetchUserRating(userId, id);
      }
    } catch (err: any) {
      set({ isLoading: false, error: err?.message || 'Movie not found' });
    }
  },

  fetchUserRating: async (userId: string, movieId: string) => {
    try {
      const res = await movieService.getUserRatingForMovie(userId, movieId);
      if ((res.status === 'success' || res.success) && res.data) {
        set({ userRating: res.data });
      } else {
        set({ userRating: null });
      }
    } catch {
      set({ userRating: null });
    }
  },

  fetchWatchlist: async (userId: string) => {
    try {
      const res = await movieService.getUserWatchlist(userId);
      if (res.status === 'success' || res.success) {
        const raw = res.data as any;
        const list = Array.isArray(raw) ? raw : (raw?.data || []);
        set({ watchlist: list });
      }
    } catch (err: any) {
      console.error(err);
    }
  },

  toggleWatchlist: async (userId: string, movieId: string) => {
    const list = get().watchlist;
    const exists = list.some((w) => w.movie_id === movieId);
    try {
      if (exists) {
        await movieService.removeFromWatchlist({ user_id: userId, movie_id: movieId });
        set({ watchlist: list.filter((w) => w.movie_id !== movieId) });
      } else {
        const res = await movieService.addToWatchlist({ user_id: userId, movie_id: movieId });
        if (res.data) {
          set({ watchlist: [...list, res.data] });
        }
      }
      return true;
    } catch {
      return false;
    }
  },

  rateMovie: async (userId: string, movieId: string, score: number) => {
    try {
      const res = await movieService.rateMovie({ user_id: userId, movie_id: movieId, score });
      if ((res.status === 'success' || res.success) && res.data) {
        set({ userRating: res.data });
        // Refresh movie details to update CineVerse average rating & vote count
        await get().fetchMovieById(movieId, userId);
        return true;
      }
      return false;
    } catch {
      return false;
    }
  },

  addReview: async (payload) => {
    try {
      const res = await movieService.createReview(payload);
      if ((res.status === 'success' || res.success) && res.data) {
        set({ reviews: [res.data, ...get().reviews] });
        return true;
      }
      return false;
    } catch {
      return false;
    }
  },

  setGenreFilter: (genre: string) => {
    set({ selectedGenre: genre });
    get().fetchMovies(genre, get().sortBy);
  },

  setSortBy: (sort: string) => {
    set({ sortBy: sort });
    get().fetchMovies(get().selectedGenre, sort);
  },
}));
