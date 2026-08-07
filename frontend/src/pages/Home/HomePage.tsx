import React, { useEffect } from 'react';
import { Link } from 'react-router-dom';
import { motion } from 'framer-motion';
import { Film, Sparkles, Users, BarChart3, Star, ArrowRight, Play, Heart, Shield } from 'lucide-react';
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

  return (
    <div className="space-y-16 text-left">
      {/* Hero Banner (Netflix / Letterboxd style) */}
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
            <span>FastAPI + React 19 Cinema Platform</span>
          </div>

          <h1 className="text-4xl sm:text-5xl lg:text-6xl font-black font-heading tracking-tight text-white leading-none">
            Where Cinema Meets <span className="gradient-text-rose">Social Intelligence</span>
          </h1>

          <p className="text-base sm:text-lg text-slate-300 leading-relaxed font-sans">
            Track your film journeys, discover AI-driven recommendations, write reviews, discuss in high-signal community hubs, and visualize movie catalog analytics.
          </p>

          <div className="flex flex-wrap items-center gap-4 pt-2">
            {isAuthenticated ? (
              <Link to="/dashboard">
                <Button size="lg" variant="primary" leftIcon={<Play className="w-5 h-5 fill-white" />}>
                  Go to Dashboard
                </Button>
              </Link>
            ) : (
              <>
                <Link to="/register">
                  <Button size="lg" variant="primary" rightIcon={<ArrowRight className="w-5 h-5" />}>
                    Join CineVerse Free
                  </Button>
                </Link>
                <Link to="/login">
                  <Button size="lg" variant="outline">
                    Sign In
                  </Button>
                </Link>
              </>
            )}
            <Link to="/movies">
              <Button size="lg" variant="ghost" leftIcon={<Film className="w-5 h-5 text-rose-400" />}>
                Explore Catalog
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
          <h3 className="text-xl font-bold font-heading text-slate-100">Intelligent Recommendation Engine</h3>
          <p className="text-xs text-slate-400 leading-relaxed">
            Content-based filtering, graph-based friend matches, and community suggestions tailored to your taste profile.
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
            Join director fan clubs, IMAX format nerds, and genre discussion forums with real-time posts and events.
          </p>
        </motion.div>

        <motion.div
          whileHover={{ y: -4 }}
          className="p-6 rounded-2xl bg-slate-900/60 border border-slate-800 backdrop-blur-md space-y-3"
        >
          <div className="w-12 h-12 rounded-xl bg-purple-500/20 text-purple-400 flex items-center justify-center font-bold">
            <BarChart3 className="w-6 h-6" />
          </div>
          <h3 className="text-xl font-bold font-heading text-slate-100">Analytics BI Dashboard</h3>
          <p className="text-xs text-slate-400 leading-relaxed">
            Interactive Recharts visualizations of your watch stats, genre distributions, rating frequency, and platform trends.
          </p>
        </motion.div>
      </section>

      {/* Featured Trending Movies Section */}
      <section className="space-y-6">
        <div className="flex items-center justify-between">
          <div>
            <h2 className="text-2xl font-bold font-heading text-slate-100 flex items-center gap-2">
              <Star className="w-6 h-6 text-amber-400 fill-amber-400" />
              <span>Top Trending Movies</span>
            </h2>
            <p className="text-xs text-slate-400">Hand-picked cinema masterpieces on CineVerse</p>
          </div>
          <Link to="/movies" className="text-xs font-semibold text-rose-400 hover:text-rose-300 flex items-center gap-1">
            View All Movies <ArrowRight className="w-3.5 h-3.5" />
          </Link>
        </div>

        <div className="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 lg:grid-cols-4 gap-6">
          {movies.slice(0, 4).map((movie) => (
            <MovieCard key={movie.id} movie={movie} />
          ))}
        </div>
      </section>
    </div>
  );
};
