import React from 'react';
import { Link } from 'react-router-dom';
import { motion } from 'framer-motion';
import { Star, Clock, Heart, Share2, Play } from 'lucide-react';
import { Movie } from '../../types';
import { Badge } from '../ui/Badge';
import { useMovieStore } from '../../store/useMovieStore';
import { useAuthStore } from '../../store/useAuthStore';

export interface MovieCardProps {
  movie: Movie;
  onShare?: (movie: Movie) => void;
  onRate?: (movie: Movie) => void;
}

export const MovieCard: React.FC<MovieCardProps> = ({ movie, onShare, onRate: _onRate }) => {
  const { user, isAuthenticated } = useAuthStore();
  const { watchlist, toggleWatchlist } = useMovieStore();

  const isSaved = watchlist.some((w) => w.movie_id === movie.id);

  const handleWatchlistClick = (e: React.MouseEvent) => {
    e.preventDefault();
    e.stopPropagation();
    if (isAuthenticated && user) {
      toggleWatchlist(user.id, movie.id);
    }
  };

  const handleShareClick = (e: React.MouseEvent) => {
    e.preventDefault();
    e.stopPropagation();
    if (onShare) onShare(movie);
  };

  return (
    <motion.div
      whileHover={{ y: -6 }}
      transition={{ duration: 0.2 }}
      className="group relative bg-slate-900/90 border border-slate-800 rounded-2xl overflow-hidden shadow-xl hover:border-rose-500/40 hover:shadow-2xl hover:shadow-rose-950/20 flex flex-col h-full"
    >
      {/* Poster Header */}
      <div className="relative aspect-[2/3] w-full overflow-hidden bg-slate-950">
        <img
          src={movie.poster_url || 'https://images.unsplash.com/photo-1534447677768-be436bb09401?w=600&auto=format&fit=crop&q=80'}
          alt={movie.title}
          className="w-full h-full object-cover transition-transform duration-500 group-hover:scale-105"
          loading="lazy"
        />
        <div className="absolute inset-0 bg-gradient-to-t from-slate-950 via-slate-950/20 to-transparent opacity-80 group-hover:opacity-90 transition-opacity" />

        {/* Rating Badge Top Right */}
        <div className="absolute top-3 right-3 flex items-center gap-1 bg-slate-950/80 backdrop-blur-md px-2.5 py-1 rounded-full border border-amber-500/30 text-amber-400 font-bold text-xs shadow-lg">
          <Star className="w-3.5 h-3.5 fill-amber-400 text-amber-400" />
          <span>{movie.rating.toFixed(1)}</span>
        </div>

        {/* Action Buttons Overlay Top Left */}
        <div className="absolute top-3 left-3 flex items-center gap-2">
          {isAuthenticated && (
            <button
              onClick={handleWatchlistClick}
              className={`p-2 rounded-full backdrop-blur-md border transition-all ${
                isSaved
                  ? 'bg-rose-600 text-white border-rose-500 shadow-lg shadow-rose-600/30'
                  : 'bg-slate-950/70 text-slate-300 border-slate-700/60 hover:text-rose-400 hover:border-rose-500/50'
              }`}
              title={isSaved ? 'Remove from Watchlist' : 'Add to Watchlist'}
            >
              <Heart className={`w-4 h-4 ${isSaved ? 'fill-white' : ''}`} />
            </button>
          )}
          <button
            onClick={handleShareClick}
            className="p-2 rounded-full bg-slate-950/70 text-slate-300 border border-slate-700/60 hover:text-cyan-400 hover:border-cyan-500/50 backdrop-blur-md transition-all"
            title="Share Movie"
          >
            <Share2 className="w-4 h-4" />
          </button>
        </div>

        {/* Hover Quick View Play Icon */}
        <div className="absolute inset-0 flex items-center justify-center opacity-0 group-hover:opacity-100 transition-opacity duration-300 pointer-events-none">
          <div className="w-14 h-14 rounded-full bg-rose-600/90 text-white flex items-center justify-center shadow-xl shadow-rose-600/40 backdrop-blur-sm transform scale-90 group-hover:scale-100 transition-transform">
            <Play className="w-6 h-6 fill-white ml-1" />
          </div>
        </div>
      </div>

      {/* Movie Details Content */}
      <div className="p-4 flex flex-col flex-1 justify-between gap-3 text-left">
        <div>
          <div className="flex items-center justify-between gap-2 mb-1">
            <Badge variant="rose">{movie.genre}</Badge>
            <div className="flex items-center gap-1 text-xs text-slate-400 font-medium">
              <Clock className="w-3.5 h-3.5" />
              <span>{movie.duration_minutes}m</span>
            </div>
          </div>

          <Link to={`/movies/${movie.id}`}>
            <h3 className="font-heading font-bold text-lg text-slate-100 group-hover:text-rose-400 transition-colors line-clamp-1">
              {movie.title}
            </h3>
          </Link>

          <p className="text-xs text-slate-400 font-medium mt-0.5">
            {movie.release_year} • Directed by <span className="text-slate-200">{movie.director || 'Unknown'}</span>
          </p>

          {movie.description && (
            <p className="text-xs text-slate-400 mt-2 line-clamp-2 leading-relaxed">
              {movie.description}
            </p>
          )}
        </div>

        {/* Streaming Platform Badges */}
        {movie.streaming_platforms && movie.streaming_platforms.length > 0 && (
          <div className="flex items-center gap-1.5 flex-wrap pt-2 border-t border-slate-800/80">
            {movie.streaming_platforms.slice(0, 2).map((platform) => (
              <span key={platform} className="text-[10px] bg-slate-800 text-slate-300 px-2 py-0.5 rounded-md font-semibold">
                {platform}
              </span>
            ))}
          </div>
        )}
      </div>
    </motion.div>
  );
};
