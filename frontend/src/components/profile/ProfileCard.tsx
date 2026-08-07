import React from 'react';
import { User } from '../../types';
import { Card } from '../ui/Card';
import { Avatar } from '../ui/Avatar';
import { Badge } from '../ui/Badge';
import { Button } from '../ui/Button';
import { Film, Users, Trophy, UserPlus, UserCheck, Activity } from 'lucide-react';
import { useAuthStore } from '../../store/useAuthStore';
import { useUserStore } from '../../store/useUserStore';

export interface ProfileCardProps {
  user: User;
}

export const ProfileCard: React.FC<ProfileCardProps> = ({ user }) => {
  const { user: currentUser } = useAuthStore();
  const { friends, addFriend, removeFriend } = useUserStore();

  const isSelf = currentUser?.id === user.id;
  const isFriend = friends.some((f) => f.id === user.id);

  const handleFriendClick = () => {
    if (!currentUser) return;
    if (isFriend) {
      removeFriend(currentUser.id, user.id);
    } else {
      addFriend(currentUser.id, user.id);
    }
  };

  return (
    <Card className="relative overflow-hidden flex flex-col gap-6 p-6 sm:p-8">
      {/* Background Ambient Banner */}
      <div className="absolute top-0 left-0 right-0 h-32 bg-gradient-to-r from-rose-900/40 via-purple-900/30 to-slate-900 border-b border-slate-800 pointer-events-none" />

      <div className="relative pt-10 flex flex-col sm:flex-row items-center sm:items-end justify-between gap-4 text-center sm:text-left">
        <div className="flex flex-col sm:flex-row items-center sm:items-end gap-4">
          <Avatar src={user.avatar_url} name={user.full_name} size="xl" className="ring-4 ring-slate-900 shadow-2xl" />
          <div>
            <h2 className="text-2xl font-black text-slate-100 font-heading">{user.full_name}</h2>
            <p className="text-sm font-semibold text-rose-400">@{user.username} {user.country && `• ${user.country}`}</p>
          </div>
        </div>

        {!isSelf && (
          <Button
            onClick={handleFriendClick}
            variant={isFriend ? 'secondary' : 'primary'}
            size="sm"
            leftIcon={isFriend ? <UserCheck className="w-4 h-4 text-emerald-400" /> : <UserPlus className="w-4 h-4" />}
          >
            {isFriend ? 'Connected' : 'Add Friend'}
          </Button>
        )}
      </div>

      {user.bio && (
        <p className="text-sm text-slate-300 leading-relaxed bg-slate-950/60 p-4 rounded-xl border border-slate-800/80 text-left">
          "{user.bio}"
        </p>
      )}

      {/* Stats Counter */}
      <div className="grid grid-cols-2 sm:grid-cols-4 gap-3 text-center">
        <div className="p-3 bg-slate-950/80 rounded-xl border border-slate-800">
          <div className="flex items-center justify-center gap-1.5 text-rose-400 mb-1">
            <Film className="w-4 h-4" />
            <span className="text-xs font-bold uppercase tracking-wider">Watched</span>
          </div>
          <p className="text-xl font-black text-slate-100">{user.movies_watched_count || 0}</p>
        </div>

        <div className="p-3 bg-slate-950/80 rounded-xl border border-slate-800">
          <div className="flex items-center justify-center gap-1.5 text-cyan-400 mb-1">
            <Users className="w-4 h-4" />
            <span className="text-xs font-bold uppercase tracking-wider">Friends</span>
          </div>
          <p className="text-xl font-black text-slate-100">{user.friends_count || 0}</p>
        </div>

        <div className="p-3 bg-slate-950/80 rounded-xl border border-slate-800">
          <div className="flex items-center justify-center gap-1.5 text-purple-400 mb-1">
            <Trophy className="w-4 h-4" />
            <span className="text-xs font-bold uppercase tracking-wider">Groups</span>
          </div>
          <p className="text-xl font-black text-slate-100">{user.communities_count || 0}</p>
        </div>

        <div className="p-3 bg-slate-950/80 rounded-xl border border-slate-800">
          <div className="flex items-center justify-center gap-1.5 text-amber-400 mb-1">
            <Activity className="w-4 h-4" />
            <span className="text-xs font-bold uppercase tracking-wider">Activity</span>
          </div>
          <p className="text-xl font-black text-slate-100">{user.activity_score || 80}%</p>
        </div>
      </div>

      {/* Favorite Genres */}
      {user.favorite_genres && user.favorite_genres.length > 0 && (
        <div className="flex items-center gap-2 flex-wrap pt-2">
          <span className="text-xs font-bold text-slate-400 uppercase tracking-wider">Favorite Genres:</span>
          {user.favorite_genres.map((genre) => (
            <Badge key={genre} variant="rose">
              {genre}
            </Badge>
          ))}
        </div>
      )}
    </Card>
  );
};
