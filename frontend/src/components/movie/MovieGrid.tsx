import React from 'react';
import { Movie } from '../../types';
import { MovieCard } from './MovieCard';
import { MovieGridSkeleton } from '../shared/LoadingSkeleton';

export interface MovieGridProps {
  movies: Movie[];
  isLoading?: boolean;
  onShare?: (movie: Movie) => void;
}

export const MovieGrid: React.FC<MovieGridProps> = ({ movies, isLoading = false, onShare }) => {
  if (isLoading) {
    return <MovieGridSkeleton count={8} />;
  }

  if (movies.length === 0) {
    return (
      <div className="py-16 text-center bg-slate-900/40 border border-slate-800 rounded-3xl p-8">
        <p className="text-lg font-bold text-slate-300 font-heading">No movies found matching criteria</p>
        <p className="text-sm text-slate-500 mt-1">Try resetting filters or searching for another title.</p>
      </div>
    );
  }

  return (
    <div className="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 lg:grid-cols-4 gap-6">
      {movies.map((movie) => (
        <MovieCard key={movie.id} movie={movie} onShare={onShare} />
      ))}
    </div>
  );
};
