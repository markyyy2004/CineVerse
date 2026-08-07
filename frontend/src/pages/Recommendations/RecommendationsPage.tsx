import React, { useEffect } from 'react';
import { Compass, Film, Users, Sparkles } from 'lucide-react';
import { useRecommendationStore } from '../../store/useRecommendationStore';
import { useAuthStore } from '../../store/useAuthStore';
import { RecommendationCard } from '../../components/recommendation/RecommendationCard';

export const RecommendationsPage: React.FC = () => {
  const { user } = useAuthStore();
  const { movieRecs, friendRecs, communityRecs, isLoading, fetchAllRecommendations } = useRecommendationStore();

  const userId = user?.id || 'u1';

  useEffect(() => {
    fetchAllRecommendations(userId);
  }, [userId, fetchAllRecommendations]);

  return (
    <div className="space-y-12 text-left">
      {/* Header */}
      <div className="border-b border-slate-800 pb-6 space-y-2">
        <div className="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-rose-500/20 text-rose-300 text-xs font-bold uppercase tracking-wider border border-rose-500/30">
          <Sparkles className="w-4 h-4 text-rose-400" />
          <span>AI & Graph Social Intelligence</span>
        </div>
        <h1 className="text-3xl font-black font-heading text-slate-100 flex items-center gap-3">
          <Compass className="w-8 h-8 text-rose-500" />
          <span>Personalized Recommendations</span>
        </h1>
        <p className="text-xs text-slate-400">
          Every single recommendation is calculated using your watch history, rating metrics, and social graph connections.
        </p>
      </div>

      {/* Section 1: Movies You Might Like */}
      <section className="space-y-6">
        <div>
          <h2 className="text-2xl font-bold font-heading text-slate-100 flex items-center gap-2">
            <Film className="w-6 h-6 text-rose-500" />
            <span>Movies You Might Like</span>
          </h2>
          <p className="text-xs text-slate-400">Content-based and collaborative filtering explanations included</p>
        </div>

        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-6">
          {movieRecs.map((rec) => (
            <RecommendationCard key={rec.movie_id} type="movie" data={rec} />
          ))}
        </div>
      </section>

      {/* Section 2: People You May Know */}
      <section className="space-y-6">
        <div>
          <h2 className="text-2xl font-bold font-heading text-slate-100 flex items-center gap-2">
            <Users className="w-6 h-6 text-cyan-400" />
            <span>People You May Know</span>
          </h2>
          <p className="text-xs text-slate-400">Film lovers with high genre overlap and mutual friends</p>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
          {friendRecs.map((rec) => (
            <RecommendationCard key={rec.user_id} type="friend" data={rec} />
          ))}
        </div>
      </section>

      {/* Section 3: Communities You Might Like */}
      <section className="space-y-6">
        <div>
          <h2 className="text-2xl font-bold font-heading text-slate-100 flex items-center gap-2">
            <Sparkles className="w-6 h-6 text-purple-400" />
            <span>Communities You Might Like</span>
          </h2>
          <p className="text-xs text-slate-400">Discussion hubs matching your favorite directors and genres</p>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
          {communityRecs.map((rec) => (
            <RecommendationCard key={rec.community_id} type="community" data={rec} />
          ))}
        </div>
      </section>
    </div>
  );
};
