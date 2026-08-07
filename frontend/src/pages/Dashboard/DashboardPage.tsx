import React, { useEffect } from 'react';
import { Link } from 'react-router-dom';
import { motion } from 'framer-motion';
import { Sparkles, Film, Users, Heart, Star, TrendingUp, ArrowRight, MessageSquare, BarChart3 } from 'lucide-react';
import { useAuthStore } from '../../store/useAuthStore';
import { useMovieStore } from '../../store/useMovieStore';
import { useRecommendationStore } from '../../store/useRecommendationStore';
import { useCommunityStore } from '../../store/useCommunityStore';
import { MovieCard } from '../../components/movie/MovieCard';
import { ProfileCard } from '../../components/profile/ProfileCard';
import { CommunityCard } from '../../components/community/CommunityCard';
import { Card } from '../../components/ui/Card';
import { Button } from '../../components/ui/Button';
import { mockReviews, mockAnalyticsSummary } from '../../services/mockData';

export const DashboardPage: React.FC = () => {
  const { user } = useAuthStore();
  const { movies, fetchMovies, watchlist, fetchWatchlist } = useMovieStore();
  const { movieRecs, friendRecs, fetchAllRecommendations } = useRecommendationStore();
  const { communities, fetchCommunities } = useCommunityStore();

  const userId = user?.id || 'u1';

  useEffect(() => {
    fetchMovies();
    fetchCommunities();
    fetchWatchlist(userId);
    fetchAllRecommendations(userId);
  }, [fetchMovies, fetchCommunities, fetchWatchlist, fetchAllRecommendations, userId]);

  return (
    <div className="space-y-10 text-left">
      {/* Welcome Banner */}
      <section className="relative rounded-3xl overflow-hidden p-8 sm:p-10 bg-gradient-to-r from-rose-950/80 via-slate-900 to-purple-950/80 border border-rose-500/30 shadow-2xl">
        <div className="relative z-10 space-y-3">
          <div className="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-rose-500/20 text-rose-300 text-xs font-bold uppercase tracking-wider border border-rose-500/30">
            <Sparkles className="w-4 h-4 text-rose-400" />
            <span>FastAPI Personalized Feed</span>
          </div>
          <h1 className="text-3xl sm:text-4xl font-black font-heading text-slate-100">
            Welcome back, <span className="gradient-text-rose">{user?.full_name || user?.username || 'Cinephile'}</span>!
          </h1>
          <p className="text-sm text-slate-300 max-w-2xl leading-relaxed">
            Here is your daily cinema intelligence feed: personalized movie recommendations, friends you may know, trending discussions, and catalog analytics.
          </p>
        </div>
      </section>

      {/* Recommended Movies Section */}
      <section className="space-y-4">
        <div className="flex items-center justify-between">
          <div>
            <h2 className="text-2xl font-bold font-heading text-slate-100 flex items-center gap-2">
              <Film className="w-6 h-6 text-rose-500" />
              <span>Recommended Movies For You</span>
            </h2>
            <p className="text-xs text-slate-400">Powered by collaborative filtering and taste overlap</p>
          </div>
          <Link to="/recommendations" className="text-xs font-semibold text-rose-400 hover:underline flex items-center gap-1">
            See All Recs <ArrowRight className="w-3.5 h-3.5" />
          </Link>
        </div>

        <div className="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 lg:grid-cols-4 gap-6">
          {movieRecs.length > 0
            ? movieRecs.map((rec) => (
                <div key={rec.movie_id} className="space-y-2">
                  <MovieCard movie={rec.movie} />
                  <div className="p-2 bg-rose-950/30 border border-rose-500/20 rounded-xl text-[11px] text-rose-300 font-medium">
                    ✨ {rec.reason}
                  </div>
                </div>
              ))
            : movies.slice(0, 3).map((movie) => <MovieCard key={movie.id} movie={movie} />)}
        </div>
      </section>

      {/* People You May Know Section */}
      <section className="space-y-4">
        <div className="flex items-center justify-between">
          <div>
            <h2 className="text-2xl font-bold font-heading text-slate-100 flex items-center gap-2">
              <Users className="w-6 h-6 text-cyan-400" />
              <span>People You May Know</span>
            </h2>
            <p className="text-xs text-slate-400">Connect with fellow film connoisseurs with mutual friends</p>
          </div>
          <Link to="/recommendations" className="text-xs font-semibold text-cyan-400 hover:underline flex items-center gap-1">
            View Social Graph <ArrowRight className="w-3.5 h-3.5" />
          </Link>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
          {friendRecs.map((rec) => (
            <div key={rec.user_id} className="space-y-2">
              <ProfileCard user={rec.user} />
              <div className="p-2 bg-cyan-950/30 border border-cyan-500/20 rounded-xl text-[11px] text-cyan-300 font-medium">
                🤝 {rec.reason} ({rec.mutual_friends} mutual friends)
              </div>
            </div>
          ))}
        </div>
      </section>

      {/* Grid Row: Trending Movies & Trending Communities */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
        {/* Trending Movies */}
        <section className="space-y-4">
          <div className="flex items-center justify-between">
            <h3 className="text-xl font-bold font-heading text-slate-100 flex items-center gap-2">
              <TrendingUp className="w-5 h-5 text-amber-400" />
              <span>Trending Masterpieces</span>
            </h3>
            <Link to="/movies" className="text-xs text-amber-400 hover:underline">Explore</Link>
          </div>
          <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
            {movies.slice(0, 2).map((m) => (
              <MovieCard key={m.id} movie={m} />
            ))}
          </div>
        </section>

        {/* Trending Communities */}
        <section className="space-y-4">
          <div className="flex items-center justify-between">
            <h3 className="text-xl font-bold font-heading text-slate-100 flex items-center gap-2">
              <Users className="w-5 h-5 text-purple-400" />
              <span>Trending Communities</span>
            </h3>
            <Link to="/communities" className="text-xs text-purple-400 hover:underline">Explore</Link>
          </div>
          <div className="grid grid-cols-1 gap-4">
            {communities.slice(0, 2).map((c) => (
              <CommunityCard key={c.id} community={c} />
            ))}
          </div>
        </section>
      </div>

      {/* Grid Row: Watchlist Preview & Recent Reviews */}
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
        {/* Watchlist Preview */}
        <section className="lg:col-span-1 space-y-4">
          <h3 className="text-xl font-bold font-heading text-slate-100 flex items-center gap-2">
            <Heart className="w-5 h-5 text-rose-500 fill-rose-500" />
            <span>My Watchlist ({watchlist.length})</span>
          </h3>
          <Card className="space-y-3">
            {watchlist.length > 0 ? (
              watchlist.slice(0, 3).map((item) => (
                <div key={item.id} className="flex items-center gap-3 p-2 rounded-xl bg-slate-950/60 border border-slate-800">
                  <img
                    src={item.movie?.poster_url || 'https://images.unsplash.com/photo-1534447677768-be436bb09401?w=200&auto=format&fit=crop&q=80'}
                    alt="Poster"
                    className="w-10 h-14 object-cover rounded-lg"
                  />
                  <div className="flex-1 min-w-0">
                    <h4 className="font-bold text-slate-100 text-sm truncate">{item.movie?.title || 'Saved Movie'}</h4>
                    <p className="text-xs text-slate-400">{item.movie?.release_year} • {item.movie?.genre}</p>
                  </div>
                </div>
              ))
            ) : (
              <p className="text-xs text-slate-400 py-4">Your watchlist is currently empty.</p>
            )}
            <Link to="/movies" className="block pt-2">
              <Button variant="outline" size="sm" className="w-full">
                Browse Movies to Save
              </Button>
            </Link>
          </Card>
        </section>

        {/* Recent Reviews */}
        <section className="lg:col-span-2 space-y-4">
          <h3 className="text-xl font-bold font-heading text-slate-100 flex items-center gap-2">
            <MessageSquare className="w-5 h-5 text-cyan-400" />
            <span>Recent Community Reviews</span>
          </h3>
          <div className="space-y-4">
            {mockReviews.map((rev) => (
              <Card key={rev.id} className="p-4 flex items-start gap-4">
                <img src={rev.user_avatar} alt={rev.user_name} className="w-10 h-10 rounded-full object-cover shrink-0 ring-2 ring-slate-800" />
                <div className="flex-1 space-y-1">
                  <div className="flex items-center justify-between">
                    <h4 className="font-bold text-slate-100 text-sm">{rev.user_name}</h4>
                    <span className="text-xs font-bold text-amber-400 flex items-center gap-1">
                      <Star className="w-3.5 h-3.5 fill-amber-400" /> {rev.rating}★
                    </span>
                  </div>
                  <p className="text-xs font-semibold text-rose-400">Reviewed: {rev.movie_title}</p>
                  <p className="text-xs text-slate-300 leading-relaxed font-sans">"{rev.review_text}"</p>
                  <p className="text-[10px] text-slate-500">{rev.timestamp} • {rev.likes_count} likes</p>
                </div>
              </Card>
            ))}
          </div>
        </section>
      </div>

      {/* Analytics Summary Banner */}
      <section className="p-6 bg-gradient-to-r from-slate-900 via-purple-950/40 to-slate-900 border border-slate-800 rounded-3xl flex flex-col md:flex-row items-center justify-between gap-6">
        <div className="space-y-1">
          <div className="flex items-center gap-2 text-purple-400 font-bold text-xs uppercase tracking-wider">
            <BarChart3 className="w-4 h-4" />
            <span>Platform Analytics Summary</span>
          </div>
          <h3 className="text-xl font-bold text-slate-100 font-heading">
            {mockAnalyticsSummary.total_users.toLocaleString()} Users active across {mockAnalyticsSummary.total_movies} Movies
          </h3>
          <p className="text-xs text-slate-400">Average Platform Rating: {mockAnalyticsSummary.average_rating}★</p>
        </div>
        <Link to="/analytics">
          <Button variant="primary" leftIcon={<BarChart3 className="w-4 h-4" />}>
            View Executive BI Dashboard
          </Button>
        </Link>
      </section>
    </div>
  );
};
