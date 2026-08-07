import React from 'react';
import { MovieRecommendation, FriendRecommendation, CommunityRecommendation } from '../../types';
import { Card } from '../ui/Card';
import { MovieCard } from '../movie/MovieCard';
import { ProfileCard } from '../profile/ProfileCard';
import { CommunityCard } from '../community/CommunityCard';
import { Sparkles } from 'lucide-react';

export interface RecommendationCardProps {
  type: 'movie' | 'friend' | 'community';
  data: MovieRecommendation | FriendRecommendation | CommunityRecommendation;
}

export const RecommendationCard: React.FC<RecommendationCardProps> = ({ type, data }) => {
  if (type === 'movie') {
    const movieRec = data as MovieRecommendation;
    return (
      <div className="flex flex-col gap-2">
        <div className="flex items-center gap-2 px-3 py-1.5 bg-rose-950/40 border border-rose-500/30 rounded-xl text-xs font-semibold text-rose-300">
          <Sparkles className="w-4 h-4 text-rose-400 shrink-0" />
          <span>{movieRec.reason}</span>
        </div>
        <MovieCard movie={movieRec.movie} />
      </div>
    );
  }

  if (type === 'friend') {
    const friendRec = data as FriendRecommendation;
    return (
      <div className="flex flex-col gap-2">
        <div className="flex items-center gap-2 px-3 py-1.5 bg-cyan-950/40 border border-cyan-500/30 rounded-xl text-xs font-semibold text-cyan-300">
          <Sparkles className="w-4 h-4 text-cyan-400 shrink-0" />
          <span>{friendRec.reason}</span>
        </div>
        <ProfileCard user={friendRec.user} />
      </div>
    );
  }

  const commRec = data as CommunityRecommendation;
  return (
    <div className="flex flex-col gap-2">
      <div className="flex items-center gap-2 px-3 py-1.5 bg-purple-950/40 border border-purple-500/30 rounded-xl text-xs font-semibold text-purple-300">
        <Sparkles className="w-4 h-4 text-purple-400 shrink-0" />
        <span>{commRec.reason}</span>
      </div>
      <CommunityCard community={commRec.community} />
    </div>
  );
};
