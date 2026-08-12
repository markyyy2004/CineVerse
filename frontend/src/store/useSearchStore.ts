import { create } from 'zustand';
import { UniversalSearchResults } from '../types';
import { searchService } from '../services/searchService';

interface SearchState {
  query: string;
  results: UniversalSearchResults;
  activeFilter: 'all' | 'movies' | 'users' | 'actors' | 'directors' | 'communities';
  isLoading: boolean;
  error: string | null;

  setQuery: (q: string) => void;
  setActiveFilter: (filter: 'all' | 'movies' | 'users' | 'actors' | 'directors' | 'communities') => void;
  executeSearch: (queryStr?: string) => Promise<void>;
  clearSearch: () => void;
}

const emptyResults: UniversalSearchResults = {
  movies: [],
  users: [],
  actors: [],
  directors: [],
  communities: [],
};

export const useSearchStore = create<SearchState>((set, get) => ({
  query: '',
  results: emptyResults,
  activeFilter: 'all',
  isLoading: false,
  error: null,

  setQuery: (q: string) => {
    set({ query: q });
    if (q.trim().length > 1) {
      get().executeSearch(q);
    } else if (q.trim().length === 0) {
      set({ results: emptyResults });
    }
  },

  setActiveFilter: (filter) => set({ activeFilter: filter }),

  executeSearch: async (queryStr) => {
    const q = queryStr ?? get().query;
    if (!q || q.trim().length === 0) return;
    set({ isLoading: true, error: null });
    try {
      const res = await searchService.universalSearch(q);
      if (res.status === 'success' || res.success) {
        set({ results: res.data, isLoading: false });
      }
    } catch (err: any) {
      set({ isLoading: false, error: err?.message || 'Search failed' });
    }
  },

  clearSearch: () => set({ query: '', results: emptyResults, activeFilter: 'all' }),
}));
