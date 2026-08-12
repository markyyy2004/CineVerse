import React, { useEffect } from 'react';
import { useParams, Link } from 'react-router-dom';
import { useUserStore } from '../../store/useUserStore';
import { useAuthStore } from '../../store/useAuthStore';
import { useMovieStore } from '../../store/useMovieStore';
import { ProfileCard } from '../../components/profile/ProfileCard';
import { Card } from '../../components/ui/Card';
import { Users, Heart, Star, Film, ArrowRight } from 'lucide-react';
import { Button } from '../../components/ui/Button';

export const ProfilePage: React.FC = () => {
  const { id } = useParams<{ id: string }>();
  const { user: currentUser } = useAuthStore();
  const { profileUser, fetchProfile, friends, fetchFriends } = useUserStore();
  const { watchlist, fetchWatchlist, reviews } = useMovieStore();

  const targetId = id || currentUser?.id || 'u1';

  useEffect(() => {
    fetchProfile(targetId);
    fetchFriends(targetId);
    fetchWatchlist(targetId);
  }, [targetId, fetchProfile, fetchFriends, fetchWatchlist]);

  const displayUser = profileUser || currentUser;

  if (!displayUser) {
    return <div className="py-20 text-center text-slate-400">Loading Profile...</div>;
  }

  const watchlistMovies = watchlist.map((item) => item.movie).filter(Boolean);

  return (
    <div className="space-y-10 text-left">
      {/* Profile Banner Card */}
      <ProfileCard user={displayUser} />

      {/* Grid: Saved Watchlist & Connected Friends */}
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
        {/* Saved Watchlist */}
        <section className="lg:col-span-2 space-y-4">
          <div className="flex items-center justify-between">
            <h3 className="text-xl font-bold font-heading text-slate-100 flex items-center gap-2">
              <Heart className="w-5 h-5 text-rose-500 fill-rose-500" />
              <span>Saved Watchlist ({watchlist.length})</span>
            </h3>
            {watchlist.length > 0 && (
              <Link to="/watchlist" className="text-xs text-rose-400 hover:text-rose-300 font-semibold flex items-center gap-1">
                View All <ArrowRight className="w-3.5 h-3.5" />
              </Link>
            )}
          </div>

          {watchlist.length > 0 ? (
            <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
              {watchlist.slice(0, 4).map((item) => {
                const m = item.movie || {
                  id: item.movie_id,
                  title: `Movie #${item.movie_id}`,
                  poster_url: 'https://images.unsplash.com/photo-1536440136628-849c177e76a1?w=500&auto=format&fit=crop&q=80',
                  release_year: 2024,
                  genre: 'Cinema',
                  rating: 8.5,
                };
                return (
                  <Link
                    key={item.id}
                    to={`/movies/${m.id}`}
                    className="flex items-center gap-3 p-3 bg-slate-900/60 border border-slate-800 rounded-2xl hover:border-slate-700 transition-all group"
                  >
                    <img src={m.poster_url} alt={m.title} className="w-14 h-20 object-cover rounded-xl shrink-0" />
                    <div className="min-w-0">
                      <h4 className="font-bold text-slate-100 text-sm group-hover:text-rose-400 transition-colors truncate">
                        {m.title}
                      </h4>
                      <p className="text-xs text-slate-400 mt-0.5">{m.release_year} • {m.genre}</p>
                      <div className="flex items-center gap-1 text-xs font-bold text-amber-400 mt-1">
                        <Star className="w-3.5 h-3.5 fill-amber-400" />
                        <span>{m.rating ? m.rating.toFixed(1) : '8.5'}</span>
                      </div>
                    </div>
                  </Link>
                );
              })}
            </div>
          ) : (
            <div className="p-8 text-center bg-slate-900/40 border border-slate-800 rounded-2xl text-slate-400 text-sm">
              Your watchlist is empty.
            </div>
          )}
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

      {/* Recent Activity & Reviews */}
      <section className="space-y-4">
        <h3 className="text-xl font-bold font-heading text-slate-100 flex items-center gap-2">
          <Star className="w-5 h-5 text-amber-400 fill-amber-400" />
          <span>Recent Activity & Written Reviews</span>
        </h3>
        {reviews.length > 0 ? (
          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            {reviews.map((rev) => (
              <Card key={rev.id} className="p-4 space-y-2">
                <div className="flex items-center justify-between">
                  <h4 className="font-bold text-slate-100 text-sm">{rev.movie_title || 'Movie Review'}</h4>
                  <span className="text-xs font-bold text-amber-400">{rev.rating || 5}★</span>
                </div>
                <p className="text-xs text-slate-300 italic font-sans">"{rev.review_text}"</p>
                <p className="text-[10px] text-slate-500">{rev.timestamp}</p>
              </Card>
            ))}
          </div>
        ) : (
          <div className="p-8 text-center bg-slate-900/40 border border-slate-800 rounded-2xl text-slate-400 text-sm">
            Your movie journey starts here.
          </div>
        )}
      </section>
    </div>
  );
};
