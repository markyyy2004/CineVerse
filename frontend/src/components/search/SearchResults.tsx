import React from 'react';
import { UniversalSearchResults } from '../../types';
import { Tabs } from '../ui/Tabs';
import { MovieCard } from '../movie/MovieCard';
import { ProfileCard } from '../profile/ProfileCard';
import { CommunityCard } from '../community/CommunityCard';
import { Card } from '../ui/Card';
import { Film, Users, User, Clapperboard, Video } from 'lucide-react';
import { useSearchStore } from '../../store/useSearchStore';

export interface SearchResultsProps {
  results: UniversalSearchResults;
  query: string;
}

export const SearchResults: React.FC<SearchResultsProps> = ({ results, query }) => {
  const { activeFilter, setActiveFilter } = useSearchStore();

  const totalMovies = results.movies?.length || 0;
  const totalUsers = results.users?.length || 0;
  const totalActors = results.actors?.length || 0;
  const totalDirectors = results.directors?.length || 0;
  const totalCommunities = results.communities?.length || 0;
  const grandTotal = totalMovies + totalUsers + totalActors + totalDirectors + totalCommunities;

  const tabOptions = [
    { id: 'all', label: 'All Results', count: grandTotal },
    { id: 'movies', label: 'Movies', count: totalMovies, icon: <Film className="w-4 h-4" /> },
    { id: 'users', label: 'Users', count: totalUsers, icon: <User className="w-4 h-4" /> },
    { id: 'actors', label: 'Actors', count: totalActors, icon: <Clapperboard className="w-4 h-4" /> },
    { id: 'directors', label: 'Directors', count: totalDirectors, icon: <Video className="w-4 h-4" /> },
    { id: 'communities', label: 'Communities', count: totalCommunities, icon: <Users className="w-4 h-4" /> },
  ];

  if (!query) {
    return (
      <div className="py-16 text-center text-slate-400">
        <p className="text-lg font-bold text-slate-300 font-heading">Start typing to search CineVerse</p>
        <p className="text-xs text-slate-500 mt-1">Search movies, user handles, cast members, and community hubs.</p>
      </div>
    );
  }

  if (grandTotal === 0) {
    return (
      <div className="py-16 text-center bg-slate-900/40 border border-slate-800 rounded-3xl p-8">
        <p className="text-lg font-bold text-slate-200 font-heading">No results found for "{query}"</p>
        <p className="text-xs text-slate-400 mt-1">Check spelling or search using another keyword.</p>
      </div>
    );
  }

  return (
    <div className="space-y-6 text-left">
      <Tabs tabs={tabOptions} activeTab={activeFilter} onChange={(id: any) => setActiveFilter(id)} />

      {/* Movies section */}
      {(activeFilter === 'all' || activeFilter === 'movies') && results.movies.length > 0 && (
        <section className="space-y-4">
          <h3 className="text-xl font-bold font-heading text-slate-100 flex items-center gap-2">
            <Film className="w-5 h-5 text-rose-500" />
            <span>Movies ({results.movies.length})</span>
          </h3>
          <div className="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 lg:grid-cols-4 gap-6">
            {results.movies.map((m) => (
              <MovieCard key={m.id} movie={m} />
            ))}
          </div>
        </section>
      )}

      {/* Users section */}
      {(activeFilter === 'all' || activeFilter === 'users') && results.users.length > 0 && (
        <section className="space-y-4">
          <h3 className="text-xl font-bold font-heading text-slate-100 flex items-center gap-2">
            <User className="w-5 h-5 text-cyan-400" />
            <span>Users ({results.users.length})</span>
          </h3>
          <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
            {results.users.map((u) => (
              <ProfileCard key={u.id} user={u} />
            ))}
          </div>
        </section>
      )}

      {/* Actors & Directors section */}
      {(activeFilter === 'all' || activeFilter === 'actors' || activeFilter === 'directors') &&
        (results.actors.length > 0 || results.directors.length > 0) && (
          <section className="space-y-4">
            <h3 className="text-xl font-bold font-heading text-slate-100 flex items-center gap-2">
              <Clapperboard className="w-5 h-5 text-amber-400" />
              <span>Cast & Crew</span>
            </h3>
            <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4">
              {results.actors.map((actor) => (
                <Card key={actor.id} hoverEffect className="flex items-center gap-3 p-4">
                  <img src={actor.photo_url} alt={actor.name} className="w-12 h-12 rounded-full object-cover ring-2 ring-slate-700" />
                  <div>
                    <h4 className="font-bold text-slate-100">{actor.name}</h4>
                    <p className="text-xs text-amber-400 font-semibold">Actor • {actor.nationality}</p>
                    <p className="text-[11px] text-slate-400 line-clamp-1">{actor.known_for?.join(', ')}</p>
                  </div>
                </Card>
              ))}

              {results.directors.map((director) => (
                <Card key={director.id} hoverEffect className="flex items-center gap-3 p-4">
                  <img src={director.photo_url} alt={director.name} className="w-12 h-12 rounded-full object-cover ring-2 ring-rose-700" />
                  <div>
                    <h4 className="font-bold text-slate-100">{director.name}</h4>
                    <p className="text-xs text-rose-400 font-semibold">Director • {director.nationality}</p>
                    <p className="text-[11px] text-slate-400 line-clamp-1">{director.known_for?.join(', ')}</p>
                  </div>
                </Card>
              ))}
            </div>
          </section>
        )}

      {/* Communities section */}
      {(activeFilter === 'all' || activeFilter === 'communities') && results.communities.length > 0 && (
        <section className="space-y-4">
          <h3 className="text-xl font-bold font-heading text-slate-100 flex items-center gap-2">
            <Users className="w-5 h-5 text-purple-400" />
            <span>Communities ({results.communities.length})</span>
          </h3>
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
            {results.communities.map((c) => (
              <CommunityCard key={c.id} community={c} />
            ))}
          </div>
        </section>
      )}
    </div>
  );
};
