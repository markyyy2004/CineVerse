import React, { useEffect } from 'react';
import { Link } from 'react-router-dom';
import { useAuthStore } from '../../store/useAuthStore';
import { useMovieStore } from '../../store/useMovieStore';
import { Heart, Star, Film, Trash2, ArrowRight } from 'lucide-react';
import { Button } from '../../components/ui/Button';

export const WatchlistPage: React.FC = () => {
  const { user } = useAuthStore();
  const { watchlist, fetchWatchlist, toggleWatchlist } = useMovieStore();

  useEffect(() => {
    if (user?.id) {
      fetchWatchlist(user.id);
    }
  }, [user?.id, fetchWatchlist]);

  const handleRemove = async (movieId: string) => {
    if (user?.id) {
      await toggleWatchlist(user.id, movieId);
    }
  };

  return (
    <div className="min-h-screen bg-slate-950 text-slate-100 py-8 px-4 sm:px-6 lg:px-8">
      <div className="max-w-7xl mx-auto space-y-8">
        {/* Header */}
        <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-4 border-b border-slate-800/80 pb-6">
          <div>
            <div className="flex items-center gap-2.5 text-rose-500 mb-1">
              <Heart className="w-6 h-6 fill-rose-500" />
              <span className="text-xs font-bold uppercase tracking-widest text-rose-400">Personal Collection</span>
            </div>
            <h1 className="text-3xl sm:text-4xl font-extrabold text-slate-100 tracking-tight font-heading">
              My Watchlist
            </h1>
            <p className="text-sm text-slate-400 mt-1">
              {watchlist.length === 1 ? '1 movie saved to watch later' : `${watchlist.length} movies saved to watch later`}
            </p>
          </div>
          <Link to="/movies">
            <Button variant="outline" rightIcon={<ArrowRight className="w-4 h-4" />}>
              Explore More Movies
            </Button>
          </Link>
        </div>

        {/* Watchlist Content */}
        {watchlist.length === 0 ? (
          <div className="flex flex-col items-center justify-center py-20 text-center bg-slate-900/40 border border-slate-800/80 rounded-2xl p-8 max-w-xl mx-auto">
            <div className="w-16 h-16 rounded-2xl bg-rose-500/10 border border-rose-500/20 flex items-center justify-center text-rose-400 mb-4">
              <Film className="w-8 h-8" />
            </div>
            <h3 className="text-xl font-bold text-slate-200 mb-2">Your watchlist is empty</h3>
            <p className="text-slate-400 text-sm max-w-sm mb-6">
              Discover stories, explore hidden gems, and click the bookmark button on any movie to save it here.
            </p>
            <Link to="/movies">
              <Button variant="primary" leftIcon={<Film className="w-4 h-4" />}>
                Explore Movies
              </Button>
            </Link>
          </div>
        ) : (
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-6">
            {watchlist.map((item) => {
              const movie = item.movie || {
                id: item.movie_id,
                title: `Movie #${item.movie_id}`,
                poster_url: 'https://images.unsplash.com/photo-1536440136628-849c177e76a1?w=500&auto=format&fit=crop&q=80',
                release_year: 2024,
                genre: 'Cinema',
                rating: 8.5,
              };

              return (
                <div
                  key={item.id}
                  className="group relative bg-slate-900/60 border border-slate-800/80 rounded-2xl overflow-hidden hover:border-slate-700 transition-all duration-300 flex flex-col"
                >
                  <Link to={`/movies/${movie.id}`} className="relative aspect-[2/3] overflow-hidden block">
                    <img
                      src={movie.poster_url}
                      alt={movie.title}
                      className="w-full h-full object-cover group-hover:scale-105 transition-transform duration-500"
                    />
                    <div className="absolute inset-0 bg-gradient-to-t from-slate-950 via-transparent to-transparent opacity-80" />
                    
                    <div className="absolute top-3 left-3 bg-slate-950/80 backdrop-blur-md px-2.5 py-1 rounded-lg border border-slate-800 flex items-center gap-1 text-xs font-bold text-amber-400">
                      <Star className="w-3.5 h-3.5 fill-amber-400 text-amber-400" />
                      {movie.rating ? movie.rating.toFixed(1) : '8.5'}
                    </div>
                  </Link>

                  <div className="p-4 flex flex-col justify-between flex-1 space-y-3">
                    <div>
                      <Link to={`/movies/${movie.id}`} className="block">
                        <h3 className="font-bold text-slate-100 group-hover:text-rose-400 transition-colors line-clamp-1">
                          {movie.title}
                        </h3>
                      </Link>
                      <div className="flex items-center gap-2 text-xs text-slate-400 mt-1">
                        <span>{movie.release_year}</span>
                        <span>•</span>
                        <span className="text-slate-300">{movie.genre}</span>
                      </div>
                    </div>

                    <div className="flex items-center justify-between pt-2 border-t border-slate-800/60">
                      <Link to={`/movies/${movie.id}`} className="text-xs text-rose-400 hover:text-rose-300 font-semibold">
                        View Details
                      </Link>
                      <button
                        onClick={() => handleRemove(movie.id)}
                        className="flex items-center gap-1 text-xs text-slate-400 hover:text-rose-400 p-1.5 rounded-lg hover:bg-rose-500/10 transition-colors"
                        title="Remove from Watchlist"
                      >
                        <Trash2 className="w-3.5 h-3.5" />
                        <span>Remove</span>
                      </button>
                    </div>
                  </div>
                </div>
              );
            })}
          </div>
        )}
      </div>
    </div>
  );
};

export default WatchlistPage;
