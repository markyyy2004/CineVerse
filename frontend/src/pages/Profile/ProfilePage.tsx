import React, { useEffect } from 'react';
import { useParams } from 'react-router-dom';
import { useUserStore } from '../../store/useUserStore';
import { useAuthStore } from '../../store/useAuthStore';
import { useMovieStore } from '../../store/useMovieStore';
import { ProfileCard } from '../../components/profile/ProfileCard';
import { MovieGrid } from '../../components/movie/MovieGrid';
import { Card } from '../../components/ui/Card';
import { Film, Users, Heart, Star, Activity } from 'lucide-react';
import { mockReviews } from '../../services/mockData';

export const ProfilePage: React.FC = () => {
  const { id } = useParams<{ id: string }>();
  const { user: currentUser } = useAuthStore();
  const { profileUser, fetchProfile, friends, fetchFriends } = useUserStore();
  const { movies, fetchMovies, watchlist } = useMovieStore();

  const targetId = id || currentUser?.id || 'u1';

  useEffect(() => {
    fetchProfile(targetId);
    fetchFriends(targetId);
    fetchMovies();
  }, [targetId, fetchProfile, fetchFriends, fetchMovies]);

  const displayUser = profileUser || currentUser;

  if (!displayUser) {
    return <div className="py-20 text-center text-slate-400">Loading Profile...</div>;
  }

  return (
    <div className="space-y-10 text-left">
      {/* Profile Banner Card */}
      <ProfileCard user={displayUser} />

      {/* Grid: Saved Watchlist & Connected Friends */}
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
        {/* Saved Watchlist */}
        <section className="lg:col-span-2 space-y-4">
          <h3 className="text-xl font-bold font-heading text-slate-100 flex items-center gap-2">
            <Heart className="w-5 h-5 text-rose-500 fill-rose-500" />
            <span>Favorite & Saved Movies</span>
          </h3>
          <MovieGrid movies={movies.slice(0, 4)} />
        </section>

        {/* Friends Social Graph */}
        <section className="space-y-4">
          <h3 className="text-xl font-bold font-heading text-slate-100 flex items-center gap-2">
            <Users className="w-5 h-5 text-cyan-400" />
            <span>Friends ({friends.length})</span>
          </h3>
          <Card className="p-4 space-y-3">
            {friends.length > 0 ? (
              friends.map((friend) => (
                <div key={friend.id} className="flex items-center gap-3 p-2.5 rounded-xl bg-slate-950/80 border border-slate-800">
                  <img src={friend.avatar_url} alt={friend.username} className="w-9 h-9 rounded-full object-cover ring-2 ring-slate-700" />
                  <div className="flex-1 min-w-0">
                    <p className="font-bold text-slate-100 text-sm truncate">{friend.full_name}</p>
                    <p className="text-xs text-rose-400">@{friend.username}</p>
                  </div>
                </div>
              ))
            ) : (
              <p className="text-xs text-slate-400 py-4">No friends connected yet.</p>
            )}
          </Card>
        </section>
      </div>

      {/* User Reviews */}
      <section className="space-y-4">
        <h3 className="text-xl font-bold font-heading text-slate-100 flex items-center gap-2">
          <Star className="w-5 h-5 text-amber-400 fill-amber-400" />
          <span>Recent Activity & Written Reviews</span>
        </h3>
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          {mockReviews.map((rev) => (
            <Card key={rev.id} className="p-4 space-y-2">
              <div className="flex items-center justify-between">
                <h4 className="font-bold text-slate-100 text-sm">{rev.movie_title}</h4>
                <span className="text-xs font-bold text-amber-400">{rev.rating}★</span>
              </div>
              <p className="text-xs text-slate-300 italic font-sans">"{rev.review_text}"</p>
              <p className="text-[10px] text-slate-500">{rev.timestamp}</p>
            </Card>
          ))}
        </div>
      </section>
    </div>
  );
};
