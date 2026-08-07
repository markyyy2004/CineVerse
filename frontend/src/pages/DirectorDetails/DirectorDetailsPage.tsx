import React, { useEffect, useState } from 'react';
import { useParams, Link } from 'react-router-dom';
import { ArrowLeft, Video, Film } from 'lucide-react';
import { Director } from '../../types';
import { movieService } from '../../services/movieService';
import { Card } from '../../components/ui/Card';
import { Badge } from '../../components/ui/Badge';
import { useMovieStore } from '../../store/useMovieStore';
import { MovieCard } from '../../components/movie/MovieCard';

export const DirectorDetailsPage: React.FC = () => {
  const { id } = useParams<{ id: string }>();
  const [director, setDirector] = useState<Director | null>(null);
  const { movies, fetchMovies } = useMovieStore();

  useEffect(() => {
    fetchMovies();
    movieService.getDirectorById(id || 'd1').then((res) => {
      if (res.data) setDirector(res.data);
    });
  }, [id, fetchMovies]);

  if (!director) {
    return <div className="py-20 text-center text-slate-400">Loading Director Profile...</div>;
  }

  return (
    <div className="space-y-8 text-left">
      <Link to="/movies" className="inline-flex items-center gap-2 text-xs font-bold text-slate-400 hover:text-white">
        <ArrowLeft className="w-4 h-4" /> Back to Catalog
      </Link>

      <Card className="flex flex-col md:flex-row items-center md:items-start gap-6 p-8">
        <img
          src={director.photo_url}
          alt={director.name}
          className="w-36 h-36 rounded-full object-cover ring-4 ring-rose-500/30 shadow-2xl shrink-0"
        />
        <div className="space-y-3 flex-1 text-center md:text-left">
          <div className="flex items-center justify-center md:justify-start gap-2">
            <Badge variant="rose" className="gap-1 font-bold">
              <Video className="w-3.5 h-3.5" /> Director
            </Badge>
            <span className="text-xs text-slate-400 font-semibold">{director.nationality} • Born {director.birth_year}</span>
          </div>

          <h1 className="text-3xl font-black font-heading text-slate-100">{director.name}</h1>
          <p className="text-sm text-slate-300 leading-relaxed">{director.bio}</p>

          {director.known_for && (
            <div className="flex flex-wrap items-center gap-2 pt-2">
              <span className="text-xs font-bold text-slate-400 uppercase tracking-wider">Directed Masterpieces:</span>
              {director.known_for.map((film) => (
                <Badge key={film} variant="cyan">
                  {film}
                </Badge>
              ))}
            </div>
          )}
        </div>
      </Card>

      <section className="space-y-4">
        <h3 className="text-2xl font-bold font-heading text-slate-100 flex items-center gap-2">
          <Film className="w-6 h-6 text-rose-500" />
          <span>Directed Movies in Catalog</span>
        </h3>
        <div className="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 lg:grid-cols-4 gap-6">
          {movies.slice(0, 4).map((m) => (
            <MovieCard key={m.id} movie={m} />
          ))}
        </div>
      </section>
    </div>
  );
};
