import React from 'react';
import { Link } from 'react-router-dom';
import { Community } from '../../types';
import { Card } from '../ui/Card';
import { Badge } from '../ui/Badge';
import { Button } from '../ui/Button';
import { Users, MessageSquare, TrendingUp } from 'lucide-react';
import { useAuthStore } from '../../store/useAuthStore';
import { useCommunityStore } from '../../store/useCommunityStore';

export interface CommunityCardProps {
  community: Community;
}

export const CommunityCard: React.FC<CommunityCardProps> = ({ community }) => {
  const { user, isAuthenticated } = useAuthStore();
  const { joinCommunity, leaveCommunity } = useCommunityStore();

  const handleJoinToggle = (e: React.MouseEvent) => {
    e.preventDefault();
    e.stopPropagation();
    if (!isAuthenticated || !user) return;
    if (community.is_member) {
      leaveCommunity(community.id, user.id);
    } else {
      joinCommunity(community.id, user.id);
    }
  };

  return (
    <Card hoverEffect className="flex flex-col justify-between overflow-hidden p-0 text-left">
      {/* Banner */}
      <div className="relative h-28 w-full overflow-hidden bg-slate-950">
        <img
          src={community.banner_url || 'https://images.unsplash.com/photo-1489599849927-2ee91cede3ba?w=1000&auto=format&fit=crop&q=80'}
          alt={community.name}
          className="w-full h-full object-cover"
        />
        <div className="absolute inset-0 bg-gradient-to-t from-slate-900 via-slate-900/40 to-transparent" />
        {community.category && (
          <div className="absolute top-3 right-3">
            <Badge variant="cyan">{community.category}</Badge>
          </div>
        )}
      </div>

      {/* Content */}
      <div className="p-5 flex flex-col flex-1 justify-between gap-4">
        <div>
          <div className="flex items-center gap-3 mb-2">
            <img
              src={community.avatar_url || 'https://images.unsplash.com/photo-1511671782779-c97d3d27a1d4?w=200&auto=format&fit=crop&q=80'}
              alt={community.name}
              className="w-10 h-10 rounded-xl object-cover ring-2 ring-slate-800 shrink-0"
            />
            <div>
              <Link to={`/communities/${community.id}`}>
                <h3 className="font-heading font-bold text-lg text-slate-100 hover:text-rose-400 transition-colors line-clamp-1">
                  {community.name}
                </h3>
              </Link>
              <div className="flex items-center gap-2 text-xs text-slate-400 font-medium">
                <span className="flex items-center gap-1">
                  <Users className="w-3.5 h-3.5 text-rose-400" />
                  {community.member_count} members
                </span>
                <span>•</span>
                <span className="flex items-center gap-1">
                  <MessageSquare className="w-3.5 h-3.5 text-cyan-400" />
                  {community.posts_count || 0} posts
                </span>
              </div>
            </div>
          </div>

          <p className="text-xs text-slate-300 line-clamp-2 leading-relaxed mt-2">
            {community.description}
          </p>
        </div>

        {community.trending_topic && (
          <div className="flex items-center gap-1.5 p-2 bg-slate-950/80 rounded-xl border border-slate-800/80 text-[11px] text-slate-300">
            <TrendingUp className="w-3.5 h-3.5 text-amber-400 shrink-0" />
            <span className="truncate font-medium">Topic: {community.trending_topic}</span>
          </div>
        )}

        {/* Join / Leave Action */}
        <div className="pt-2 border-t border-slate-800">
          <Button
            onClick={handleJoinToggle}
            variant={community.is_member ? 'secondary' : 'primary'}
            size="sm"
            className="w-full"
          >
            {community.is_member ? 'Joined Community' : 'Join Community'}
          </Button>
        </div>
      </div>
    </Card>
  );
};
