import React, { useEffect } from 'react';
import { Film, Filter, SlidersHorizontal, Search } from 'lucide-react';
import { useMovieStore } from '../../store/useMovieStore';
import { MovieGrid } from '../../components/movie/MovieGrid';
import { Input } from '../../components/ui/Input';

const GENRES = ['All', 'Sci-Fi', 'Action', 'Drama', 'Biography', 'Thriller', 'Animation'];

export const MoviesPage: React.FC = () => {
  const { movies, isLoading, selectedGenre, sortBy, setGenreFilter, setSortBy, fetchMovies } = useMovieStore();
  const [search, setSearch] = React.useState('');

  useEffect(() => {
    fetchMovies();
  }, [fetchMovies]);

  const movieArray = Array.isArray(movies) ? movies : [];
  const filtered = movieArray.filter((m) => {
    const matchesGenre = selectedGenre === 'All' || !m.genre || m.genre.toLowerCase() === selectedGenre.toLowerCase();
    const matchesSearch = !search || m.title?.toLowerCase().includes(search.toLowerCase()) || m.director?.toLowerCase().includes(search.toLowerCase());
    return matchesGenre && matchesSearch;
  });

  return (
    <div className="space-y-8 text-left">
      {/* Header */}
      <div className="flex flex-col md:flex-row items-start md:items-center justify-between gap-4 border-b border-slate-800 pb-6">
        <div>
          <h1 className="text-3xl font-black font-heading text-slate-100 flex items-center gap-3">
            <Film className="w-8 h-8 text-rose-500" />
            <span>Movie Catalog</span>
          </h1>
          <p className="text-xs text-slate-400 mt-1">Explore top rated, newly released, and classic cinema masterpieces</p>
        </div>

        {/* Filter controls */}
        <div className="flex flex-wrap items-center gap-3 w-full md:w-auto">
          <div className="w-full sm:w-64">
            <Input
              placeholder="Filter titles..."
              value={search}
              onChange={(e) => setSearch(e.target.value)}
              leftIcon={<Search className="w-4 h-4 text-slate-400" />}
            />
          </div>

          <div className="flex items-center gap-2">
            <SlidersHorizontal className="w-4 h-4 text-slate-400" />
            <select
              value={sortBy}
              onChange={(e) => setSortBy(e.target.value)}
              className="bg-slate-900 text-slate-200 border border-slate-800 rounded-xl px-3 py-2 text-sm focus:outline-none focus:border-rose-500 font-semibold"
            >
              <option value="rating">Sort by Rating</option>
              <option value="year">Sort by Release Year</option>
            </select>
          </div>
        </div>
      </div>

      {/* Genre Pills */}
      <div className="flex items-center gap-2 overflow-x-auto no-scrollbar pb-2">
        <Filter className="w-4 h-4 text-rose-400 shrink-0 mr-1" />
        {GENRES.map((genre) => {
          const isActive = selectedGenre === genre;
          return (
            <button
              key={genre}
              onClick={() => setGenreFilter(genre)}
              className={`px-4 py-1.5 rounded-full text-xs font-bold transition-all whitespace-nowrap select-none ${
                isActive
                  ? 'bg-rose-600 text-white shadow-md shadow-rose-600/30'
                  : 'bg-slate-900 text-slate-400 border border-slate-800 hover:text-white hover:border-slate-700'
              }`}
            >
              {genre}
            </button>
          );
        })}
      </div>

      {/* Grid */}
      <MovieGrid movies={filtered} isLoading={isLoading} />
    </div>
  );
};
