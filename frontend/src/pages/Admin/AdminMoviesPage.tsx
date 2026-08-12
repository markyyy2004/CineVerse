import React, { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import { Film, Plus, Edit, Trash2, Search, Star, Play, CheckCircle, XCircle } from 'lucide-react';
import { Card } from '../../components/ui/Card';
import { Button } from '../../components/ui/Button';
import { Badge } from '../../components/ui/Badge';
import { Input } from '../../components/ui/Input';
import { Movie } from '../../types';
import { adminService } from '../../services/adminService';

export const AdminMoviesPage: React.FC = () => {
  const [movies, setMovies] = useState<Movie[]>([]);
  const [isLoading, setIsLoading] = useState(true);
  const [search, setSearch] = useState('');
  const [page, setPage] = useState(1);
  const [totalItems, setTotalItems] = useState(0);
  const [deleteTarget, setDeleteTarget] = useState<Movie | null>(null);
  const [isDeleting, setIsDeleting] = useState(false);

  useEffect(() => {
    loadMovies();
  }, [page, search]);

  const loadMovies = async () => {
    setIsLoading(true);
    try {
      const res = await adminService.getMovies({ page, limit: 15, search });
      if ((res.status === 'success' || res.success) && res.data) {
        setMovies(res.data);
        setTotalItems(res.total_items || res.data.length);
      }
    } catch (err) {
      console.error('Failed to load admin movies:', err);
    } finally {
      setIsLoading(false);
    }
  };

  const handleDeleteConfirm = async () => {
    if (!deleteTarget) return;
    setIsDeleting(true);
    try {
      await adminService.deleteMovie(deleteTarget.id, false);
      setDeleteTarget(null);
      loadMovies();
    } catch (err) {
      console.error('Failed to delete movie:', err);
    } finally {
      setIsDeleting(false);
    }
  };

  return (
    <div className="space-y-6 text-left max-w-7xl mx-auto">
      {/* Top Header */}
      <div className="flex flex-col sm:flex-row items-start sm:items-center justify-between gap-4">
        <div>
          <h1 className="text-2xl sm:text-3xl font-black font-heading text-slate-100 flex items-center gap-2">
            <Film className="w-7 h-7 text-rose-500" />
            <span>Movie Catalog Management</span>
          </h1>
          <p className="text-xs text-slate-400">
            Search, edit, update poster/backdrop URLs, IMDb ratings, and trailers
          </p>
        </div>

        <Link to="/admin/movies/new">
          <Button variant="primary" leftIcon={<Plus className="w-4 h-4" />}>
            + Add Movie
          </Button>
        </Link>
      </div>

      {/* Admin Sub-navigation Links */}
      <div className="flex items-center gap-2 overflow-x-auto pb-2 border-b border-slate-800">
        <Link to="/admin/dashboard" className="px-4 py-2 rounded-xl text-xs font-bold text-slate-400 hover:text-slate-100 hover:bg-slate-900 transition-colors">
          Dashboard
        </Link>
        <Link to="/admin/movies" className="px-4 py-2 rounded-xl text-xs font-bold bg-rose-600/20 text-rose-400 border border-rose-500/30">
          Movie Catalog
        </Link>
        <Link to="/admin/users" className="px-4 py-2 rounded-xl text-xs font-bold text-slate-400 hover:text-slate-100 hover:bg-slate-900 transition-colors">
          Users
        </Link>
        <Link to="/admin/reviews" className="px-4 py-2 rounded-xl text-xs font-bold text-slate-400 hover:text-slate-100 hover:bg-slate-900 transition-colors">
          Reviews
        </Link>
        <Link to="/admin/analytics" className="px-4 py-2 rounded-xl text-xs font-bold text-slate-400 hover:text-slate-100 hover:bg-slate-900 transition-colors">
          Analytics
        </Link>
        <Link to="/admin/logs" className="px-4 py-2 rounded-xl text-xs font-bold text-slate-400 hover:text-slate-100 hover:bg-slate-900 transition-colors">
          Audit Logs
        </Link>
      </div>

      {/* Filter / Search Bar */}
      <Card className="p-4 flex items-center justify-between gap-4">
        <div className="flex-1 max-w-md">
          <Input
            placeholder="Search movie catalog by title..."
            value={search}
            onChange={(e) => {
              setSearch(e.target.value);
              setPage(1);
            }}
            leftIcon={<Search className="w-4 h-4 text-slate-400" />}
          />
        </div>
        <p className="text-xs font-semibold text-slate-400">Total: {totalItems} movies</p>
      </Card>

      {/* Movies Table */}
      <Card className="overflow-hidden border border-slate-800">
        <div className="overflow-x-auto">
          <table className="w-full text-left text-xs border-collapse">
            <thead>
              <tr className="bg-slate-950/80 border-b border-slate-800 text-slate-400 uppercase font-bold tracking-wider">
                <th className="py-3.5 px-4">Movie</th>
                <th className="py-3.5 px-4">Year</th>
                <th className="py-3.5 px-4">IMDb Rating</th>
                <th className="py-3.5 px-4">CineVerse Rating</th>
                <th className="py-3.5 px-4">Trailer Status</th>
                <th className="py-3.5 px-4">Flags</th>
                <th className="py-3.5 px-4 text-right">Actions</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-slate-800/60 font-medium">
              {isLoading ? (
                <tr>
                  <td colSpan={7} className="py-8 text-center text-slate-500">
                    Loading movies catalog...
                  </td>
                </tr>
              ) : movies.length > 0 ? (
                movies.map((m) => (
                  <tr key={m.id} className="hover:bg-slate-900/60 transition-colors">
                    <td className="py-3 px-4 flex items-center gap-3">
                      <img
                        src={m.poster_url || m.poster_path || 'https://images.unsplash.com/photo-1534447677768-be436bb09401?w=100'}
                        alt={m.title}
                        className="w-10 h-14 object-cover rounded-lg border border-slate-700 shrink-0"
                      />
                      <div>
                        <Link to={`/movies/${m.id}`} className="font-bold text-slate-100 text-sm hover:text-rose-400 transition-colors">
                          {m.title}
                        </Link>
                        <p className="text-[11px] text-slate-400">{m.genre || 'Sci-Fi'}</p>
                      </div>
                    </td>
                    <td className="py-3 px-4 text-slate-300 font-bold">{m.release_year}</td>
                    <td className="py-3 px-4">
                      {m.imdb_rating ? (
                        <span className="inline-flex items-center gap-1 font-bold text-amber-400 bg-amber-500/10 px-2 py-0.5 rounded-full border border-amber-500/20">
                          <Star className="w-3 h-3 fill-amber-400" />
                          {m.imdb_rating.toFixed(1)} / 10
                        </span>
                      ) : (
                        <span className="text-slate-500 italic">Not set</span>
                      )}
                    </td>
                    <td className="py-3 px-4 text-purple-300 font-bold">
                      {(m.cineverse_rating || m.rating || 4.5).toFixed(1)} ★
                    </td>
                    <td className="py-3 px-4">
                      {m.youtube_video_id || m.youtube_trailer_url ? (
                        <span className="inline-flex items-center gap-1 text-[11px] font-semibold text-emerald-400">
                          <Play className="w-3 h-3 fill-emerald-400" /> Embedded
                        </span>
                      ) : (
                        <span className="text-[11px] text-slate-500">Unavailable</span>
                      )}
                    </td>
                    <td className="py-3 px-4 flex items-center gap-1.5 flex-wrap">
                      {m.featured && (
                        <Badge variant="rose" className="text-[10px]">Featured</Badge>
                      )}
                      {m.trending && (
                        <Badge variant="purple" className="text-[10px]">Trending</Badge>
                      )}
                    </td>
                    <td className="py-3 px-4 text-right">
                      <div className="flex items-center justify-end gap-2">
                        <Link to={`/admin/movies/${m.id}/edit`}>
                          <Button size="sm" variant="ghost" className="p-1.5 hover:bg-slate-800 text-slate-300">
                            <Edit className="w-4 h-4" />
                          </Button>
                        </Link>
                        <Button
                          size="sm"
                          variant="ghost"
                          onClick={() => setDeleteTarget(m)}
                          className="p-1.5 hover:bg-red-950/60 text-red-400"
                        >
                          <Trash2 className="w-4 h-4" />
                        </Button>
                      </div>
                    </td>
                  </tr>
                ))
              ) : (
                <tr>
                  <td colSpan={7} className="py-8 text-center text-slate-500">
                    No movies found.
                  </td>
                </tr>
              )}
            </tbody>
          </table>
        </div>
      </Card>

      {/* Delete Confirmation Modal */}
      {deleteTarget && (
        <div className="fixed inset-0 z-50 flex items-center justify-center p-4 bg-slate-950/80 backdrop-blur-sm">
          <Card className="w-full max-w-md p-6 space-y-4 bg-slate-900 border-slate-800">
            <h3 className="text-lg font-bold text-slate-100">Delete Movie Confirmation</h3>
            <p className="text-xs text-slate-300">
              Are you sure you want to remove <span className="font-bold text-rose-400">"{deleteTarget.title}"</span> from the catalog? This operation will soft-delete the movie entry while preserving existing user ratings and reviews.
            </p>

            <div className="flex items-center justify-end gap-3 pt-4 border-t border-slate-800">
              <Button variant="ghost" size="sm" onClick={() => setDeleteTarget(null)}>
                Cancel
              </Button>
              <Button variant="danger" size="sm" isLoading={isDeleting} onClick={handleDeleteConfirm}>
                Confirm Delete
              </Button>
            </div>
          </Card>
        </div>
      )}
    </div>
  );
};
