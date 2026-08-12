import React, { useEffect } from 'react';
import { Link } from 'react-router-dom';
import { motion } from 'framer-motion';
import { Film, Sparkles, Users, BarChart3, Star, ArrowRight, Play } from 'lucide-react';
import { Button } from '../../components/ui/Button';
import { MovieCard } from '../../components/movie/MovieCard';
import { useMovieStore } from '../../store/useMovieStore';
import { useAuthStore } from '../../store/useAuthStore';

export const HomePage: React.FC = () => {
  const { movies, fetchMovies } = useMovieStore();
  const { isAuthenticated } = useAuthStore();

  useEffect(() => {
    fetchMovies();
  }, [fetchMovies]);

  const trendingMovies = movies.slice(0, 4);
  const popularMovies = movies.slice(2, 6);
  const topRatedMovies = [...movies].sort((a, b) => b.rating - a.rating).slice(0, 4);
  const recentlyAdded = [...movies].reverse().slice(0, 4);

  return (
    <div className="space-y-16 text-left">
      {/* Hero Section */}
      <section className="relative rounded-3xl overflow-hidden border border-slate-800 bg-slate-950 p-8 sm:p-12 md:p-16 flex flex-col justify-end min-h-[480px]">
        {/* Backdrop Image & Ambient Gradients */}
        <img
          src="https://images.unsplash.com/photo-1451187580459-43490279c0fa?w=1600&auto=format&fit=crop&q=80"
          alt="CineVerse Hero"
          className="absolute inset-0 w-full h-full object-cover opacity-40 mix-blend-luminosity"
        />
        <div className="absolute inset-0 bg-gradient-to-t from-slate-950 via-slate-950/70 to-rose-950/20" />
        <div className="absolute inset-0 bg-[radial-gradient(ellipse_at_top_right,_var(--tw-gradient-stops))] from-rose-600/20 via-transparent to-transparent" />

        <div className="relative z-10 max-w-2xl space-y-6">
          <div className="inline-flex items-center gap-2 px-3.5 py-1.5 rounded-full bg-rose-500/20 border border-rose-500/30 text-rose-300 text-xs font-bold uppercase tracking-wider backdrop-blur-md">
            <Sparkles className="w-4 h-4 text-rose-400" />
            <span>AI-Powered Movie Recommendation Platform</span>
          </div>

          <h1 className="text-4xl sm:text-5xl lg:text-6xl font-black font-heading tracking-tight text-white leading-none">
            CINE<span className="text-rose-500">VERSE</span>
          </h1>

          <p className="text-xl sm:text-2xl font-bold text-rose-300 tracking-wide font-heading">
            Discover movies you'll love.
          </p>

          <p className="text-base sm:text-lg text-slate-300 leading-relaxed font-sans">
            Explore stories, discover hidden gems, and get personalized recommendations based on what you watch.
          </p>

          <div className="flex flex-wrap items-center gap-4 pt-2">
            <Link to="/movies">
              <Button size="lg" variant="primary" rightIcon={<ArrowRight className="w-5 h-5" />}>
                Explore Movies
              </Button>
            </Link>
            <Link to="/recommendations">
              <Button size="lg" variant="outline" leftIcon={<Sparkles className="w-5 h-5 text-rose-400" />}>
                Get Recommendations
              </Button>
            </Link>
          </div>
        </div>
      </section>

      {/* Feature Highlights Grid */}
      <section className="grid grid-cols-1 md:grid-cols-3 gap-6">
        <motion.div
          whileHover={{ y: -4 }}
          className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 backdrop-blur-md space-y-3"
        >
          <div className="w-12 h-12 rounded-xl bg-rose-500/20 text-rose-400 flex items-center justify-center font-bold">
            <Sparkles className="w-6 h-6" />
          </div>
          <h3 className="text-xl font-bold font-heading text-slate-100">Personalized Discovery</h3>
          <p className="text-xs text-slate-400 leading-relaxed">
            Smart recommendations curated dynamically based on your viewing preferences and rating history.
          </p>
        </motion.div>

        <motion.div
          whileHover={{ y: -4 }}
          className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 backdrop-blur-md space-y-3"
        >
          <div className="w-12 h-12 rounded-xl bg-cyan-500/20 text-cyan-400 flex items-center justify-center font-bold">
            <Users className="w-6 h-6" />
          </div>
          <h3 className="text-xl font-bold font-heading text-slate-100">Cinephile Communities</h3>
          <p className="text-xs text-slate-400 leading-relaxed">
            Connect with film enthusiasts, share reviews, and discuss iconic directors and cinematic masterpieces.
          </p>
        </motion.div>

        <motion.div
          whileHover={{ y: -4 }}
          className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 backdrop-blur-md space-y-3"
        >
          <div className="w-12 h-12 rounded-xl bg-purple-500/20 text-purple-400 flex items-center justify-center font-bold">
            <BarChart3 className="w-6 h-6" />
          </div>
          <h3 className="text-xl font-bold font-heading text-slate-100">Catalog Analytics</h3>
          <p className="text-xs text-slate-400 leading-relaxed">
            Visualize your personal watching habits, favorite genres, rating distributions, and cinema trends.
          </p>
        </motion.div>
      </section>

      {/* Section 1: Trending Now */}
      <section className="space-y-6">
        <div className="flex items-center justify-between">
          <div>
            <h2 className="text-2xl font-bold font-heading text-slate-100 flex items-center gap-2">
              <Star className="w-6 h-6 text-amber-400 fill-amber-400" />
              <span>Trending Now</span>
            </h2>
            <p className="text-xs text-slate-400">Popular movies generating buzz across the platform</p>
          </div>
          <Link to="/movies" className="text-xs font-semibold text-rose-400 hover:text-rose-300 flex items-center gap-1">
            View All Movies <ArrowRight className="w-3.5 h-3.5" />
          </Link>
        </div>

        {trendingMovies.length > 0 ? (
          <div className="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 lg:grid-cols-4 gap-6">
            {trendingMovies.map((movie) => (
              <MovieCard key={movie.id} movie={movie} />
            ))}
          </div>
        ) : (
          <div className="p-8 text-center bg-slate-900/40 border border-slate-800 rounded-2xl text-slate-400 text-sm">
            No trending movies available yet.
          </div>
        )}
      </section>

      {/* Section 2: Recommended For You */}
      <section className="space-y-6">
        <div className="flex items-center justify-between">
          <div>
            <h2 className="text-2xl font-bold font-heading text-slate-100 flex items-center gap-2">
              <Sparkles className="w-6 h-6 text-rose-500" />
              <span>Recommended For You</span>
            </h2>
            <p className="text-xs text-slate-400">Handpicked selections matched to your taste profile</p>
          </div>
          <Link to="/recommendations" className="text-xs font-semibold text-rose-400 hover:text-rose-300 flex items-center gap-1">
            Get Recommendations <ArrowRight className="w-3.5 h-3.5" />
          </Link>
        </div>

        {popularMovies.length > 0 ? (
          <div className="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 lg:grid-cols-4 gap-6">
            {popularMovies.map((movie) => (
              <MovieCard key={movie.id} movie={movie} />
            ))}
          </div>
        ) : (
          <div className="p-8 text-center bg-slate-900/40 border border-slate-800 rounded-2xl text-slate-400 text-sm">
            Rate a few movies to personalize your recommendations.
          </div>
        )}
      </section>

      {/* Section 3: Top Rated */}
      {topRatedMovies.length > 0 && (
        <section className="space-y-6">
          <div className="flex items-center justify-between">
            <div>
              <h2 className="text-2xl font-bold font-heading text-slate-100 flex items-center gap-2">
                <Film className="w-6 h-6 text-cyan-400" />
                <span>Top Rated</span>
              </h2>
              <p className="text-xs text-slate-400">Highest rated cinema masterpieces</p>
            </div>
            <Link to="/movies" className="text-xs font-semibold text-cyan-400 hover:text-cyan-300 flex items-center gap-1">
              Explore Catalog <ArrowRight className="w-3.5 h-3.5" />
            </Link>
          </div>

          <div className="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 lg:grid-cols-4 gap-6">
            {topRatedMovies.map((movie) => (
              <MovieCard key={movie.id} movie={movie} />
            ))}
          </div>
        </section>
      )}

      {/* Section 4: Recently Added */}
      {recentlyAdded.length > 0 && (
        <section className="space-y-6">
          <div className="flex items-center justify-between">
            <div>
              <h2 className="text-2xl font-bold font-heading text-slate-100 flex items-center gap-2">
                <Play className="w-6 h-6 text-purple-400" />
                <span>Recently Added</span>
              </h2>
              <p className="text-xs text-slate-400">Fresh additions to the CineVerse catalog</p>
            </div>
            <Link to="/movies" className="text-xs font-semibold text-purple-400 hover:text-purple-300 flex items-center gap-1">
              View Catalog <ArrowRight className="w-3.5 h-3.5" />
            </Link>
          </div>

          <div className="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 lg:grid-cols-4 gap-6">
            {recentlyAdded.map((movie) => (
              <MovieCard key={movie.id} movie={movie} />
            ))}
          </div>
        </section>
      )}
    </div>
  );
};
