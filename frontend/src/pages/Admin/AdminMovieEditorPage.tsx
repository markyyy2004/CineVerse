import React, { useEffect, useState } from 'react';
import { useNavigate, useParams, Link } from 'react-router-dom';
import { Film, Save, ArrowLeft, Trash2, Star, Play, Check, AlertCircle } from 'lucide-react';
import { Card } from '../../components/ui/Card';
import { Button } from '../../components/ui/Button';
import { Input } from '../../components/ui/Input';
import { adminService, AdminMoviePayload } from '../../services/adminService';

export const AdminMovieEditorPage: React.FC = () => {
  const { id } = useParams<{ id: string }>();
  const isEditMode = !!id && id !== 'new';
  const navigate = useNavigate();

  const [formData, setFormData] = useState<AdminMoviePayload>({
    title: '',
    original_title: '',
    overview: '',
    release_year: 2024,
    runtime: 120,
    poster_url: '',
    backdrop_url: '',
    director: '',
    imdb_rating: 8.5,
    imdb_vote_count: 50000,
    imdb_url: '',
    youtube_trailer_url: '',
    featured: false,
    trending: false,
  });

  const [isLoading, setIsLoading] = useState(false);
  const [isSaving, setIsSaving] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [successMessage, setSuccessMessage] = useState<string | null>(null);

  useEffect(() => {
    if (isEditMode && id) {
      loadMovieData(id);
    }
  }, [id, isEditMode]);

  const loadMovieData = async (movieId: string) => {
    setIsLoading(true);
    try {
      const res = await adminService.getMovieById(movieId);
      if ((res.status === 'success' || res.success) && res.data) {
        const m = res.data;
        setFormData({
          title: m.title || '',
          original_title: m.original_title || m.title || '',
          overview: m.description || m.synopsis || '',
          release_year: m.release_year || 2024,
          runtime: m.duration_minutes || 120,
          poster_url: m.poster_url || '',
          backdrop_url: m.backdrop_url || '',
          director: m.director || '',
          imdb_rating: m.imdb_rating || 0.0,
          imdb_vote_count: m.imdb_vote_count || 0,
          imdb_url: m.imdb_url || '',
          youtube_trailer_url: m.youtube_trailer_url || (m.youtube_video_id ? `https://www.youtube.com/watch?v=${m.youtube_video_id}` : ''),
          featured: !!m.featured,
          trending: !!m.trending,
        });
      }
    } catch (err: any) {
      setError(err?.response?.data?.detail || 'Failed to load movie details');
    } finally {
      setIsLoading(false);
    }
  };

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setError(null);
    setSuccessMessage(null);

    if (!formData.title.trim()) {
      setError('Movie Title is required.');
      return;
    }

    if (formData.imdb_rating !== undefined && (formData.imdb_rating < 0 || formData.imdb_rating > 10)) {
      setError('IMDb Rating must be between 0.0 and 10.0.');
      return;
    }

    setIsSaving(true);
    try {
      if (isEditMode && id) {
        await adminService.updateMovie(id, formData);
        setSuccessMessage('Movie changes saved successfully!');
      } else {
        const res = await adminService.createMovie(formData);
        if ((res.status === 'success' || res.success) && res.data?.id) {
          navigate(`/admin/movies/${res.data.id}/edit`);
        }
      }
    } catch (err: any) {
      setError(err?.response?.data?.detail || 'Failed to save movie details.');
    } finally {
      setIsSaving(false);
    }
  };

  if (isLoading) {
    return (
      <div className="py-20 text-center text-slate-400">
        <p className="text-lg font-bold">Loading Movie Editor...</p>
      </div>
    );
  }

  return (
    <div className="space-y-6 text-left max-w-4xl mx-auto">
      {/* Back Link & Title */}
      <div className="flex items-center justify-between">
        <Link to="/admin/movies" className="inline-flex items-center gap-2 text-xs font-bold text-slate-400 hover:text-white">
          <ArrowLeft className="w-4 h-4" /> Back to Catalog CRUD
        </Link>
        <h1 className="text-xl font-bold font-heading text-slate-100 flex items-center gap-2">
          <Film className="w-5 h-5 text-rose-500" />
          <span>{isEditMode ? `Edit Movie: ${formData.title}` : 'Add New Movie to Master Catalog'}</span>
        </h1>
      </div>

      {error && (
        <div className="p-4 bg-red-950/80 border border-red-500/40 rounded-2xl text-xs text-red-300 flex items-center gap-2">
          <AlertCircle className="w-4 h-4 text-red-400 shrink-0" />
          <span>{error}</span>
        </div>
      )}

      {successMessage && (
        <div className="p-4 bg-emerald-950/80 border border-emerald-500/40 rounded-2xl text-xs text-emerald-300 flex items-center gap-2">
          <Check className="w-4 h-4 text-emerald-400 shrink-0" />
          <span>{successMessage}</span>
        </div>
      )}

      <form onSubmit={handleSubmit} className="space-y-6">
        <Card className="p-6 space-y-6">
          <h3 className="text-base font-bold font-heading text-slate-100 border-b border-slate-800 pb-3">
            General Information
          </h3>

          <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
            <Input
              label="Movie Title *"
              value={formData.title}
              onChange={(e) => setFormData({ ...formData, title: e.target.value })}
              placeholder="e.g. The Dark Knight"
              required
            />

            <Input
              label="Original Title"
              value={formData.original_title}
              onChange={(e) => setFormData({ ...formData, original_title: e.target.value })}
              placeholder="e.g. The Dark Knight"
            />
          </div>

          <div className="grid grid-cols-1 sm:grid-cols-3 gap-4">
            <Input
              label="Release Year"
              type="number"
              value={formData.release_year}
              onChange={(e) => setFormData({ ...formData, release_year: parseInt(e.target.value) || 2024 })}
            />

            <Input
              label="Runtime (minutes)"
              type="number"
              value={formData.runtime}
              onChange={(e) => setFormData({ ...formData, runtime: parseInt(e.target.value) || 120 })}
            />

            <Input
              label="Director"
              value={formData.director}
              onChange={(e) => setFormData({ ...formData, director: e.target.value })}
              placeholder="e.g. Christopher Nolan"
            />
          </div>

          <div>
            <label className="text-xs font-semibold uppercase tracking-wider text-slate-300 mb-1 block">
              Overview / Synopsis
            </label>
            <textarea
              rows={4}
              value={formData.overview}
              onChange={(e) => setFormData({ ...formData, overview: e.target.value })}
              placeholder="Enter plot summary..."
              className="w-full bg-slate-900 text-slate-200 border border-slate-800 rounded-xl p-3 text-sm focus:outline-none focus:border-rose-500"
            />
          </div>
        </Card>

        {/* Media Assets Card */}
        <Card className="p-6 space-y-6">
          <h3 className="text-base font-bold font-heading text-slate-100 border-b border-slate-800 pb-3">
            Media & Trailer Assets
          </h3>

          <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
            <Input
              label="Poster Image URL"
              value={formData.poster_url}
              onChange={(e) => setFormData({ ...formData, poster_url: e.target.value })}
              placeholder="https://images.unsplash.com/..."
            />

            <Input
              label="Backdrop Image URL"
              value={formData.backdrop_url}
              onChange={(e) => setFormData({ ...formData, backdrop_url: e.target.value })}
              placeholder="https://images.unsplash.com/..."
            />
          </div>

          <Input
            label="YouTube Trailer URL"
            value={formData.youtube_trailer_url}
            onChange={(e) => setFormData({ ...formData, youtube_trailer_url: e.target.value })}
            placeholder="https://www.youtube.com/watch?v=VIDEO_ID"
            leftIcon={<Play className="w-4 h-4 text-rose-500" />}
          />
        </Card>

        {/* IMDb Explicit Rating Metadata */}
        <Card className="p-6 space-y-6">
          <h3 className="text-base font-bold font-heading text-amber-400 flex items-center gap-2 border-b border-slate-800 pb-3">
            <Star className="w-5 h-5 fill-amber-400" />
            <span>IMDb Controlled Metadata</span>
          </h3>

          <div className="grid grid-cols-1 sm:grid-cols-3 gap-4">
            <Input
              label="IMDb Rating (0.0 - 10.0)"
              type="number"
              step="0.1"
              min="0"
              max="10"
              value={formData.imdb_rating}
              onChange={(e) => setFormData({ ...formData, imdb_rating: parseFloat(e.target.value) || 0.0 })}
            />

            <Input
              label="IMDb Vote Count"
              type="number"
              value={formData.imdb_vote_count}
              onChange={(e) => setFormData({ ...formData, imdb_vote_count: parseInt(e.target.value) || 0 })}
            />

            <Input
              label="IMDb Source URL"
              value={formData.imdb_url}
              onChange={(e) => setFormData({ ...formData, imdb_url: e.target.value })}
              placeholder="https://www.imdb.com/title/tt..."
            />
          </div>
        </Card>

        {/* Featured & Trending Toggles */}
        <Card className="p-6 space-y-4">
          <h3 className="text-base font-bold font-heading text-slate-100 border-b border-slate-800 pb-3">
            Catalog Visibility Flags
          </h3>

          <div className="flex items-center gap-6">
            <label className="flex items-center gap-2.5 cursor-pointer">
              <input
                type="checkbox"
                checked={formData.featured}
                onChange={(e) => setFormData({ ...formData, featured: e.target.checked })}
                className="w-4 h-4 rounded text-rose-600 focus:ring-rose-500 bg-slate-900 border-slate-700"
              />
              <span className="text-sm font-semibold text-slate-200">Featured Movie</span>
            </label>

            <label className="flex items-center gap-2.5 cursor-pointer">
              <input
                type="checkbox"
                checked={formData.trending}
                onChange={(e) => setFormData({ ...formData, trending: e.target.checked })}
                className="w-4 h-4 rounded text-purple-600 focus:ring-purple-500 bg-slate-900 border-slate-700"
              />
              <span className="text-sm font-semibold text-slate-200">Trending Movie</span>
            </label>
          </div>
        </Card>

        {/* Action Buttons */}
        <div className="flex items-center justify-end gap-4 pt-4 border-t border-slate-800">
          <Link to="/admin/movies">
            <Button variant="ghost">Cancel</Button>
          </Link>
          <Button type="submit" variant="primary" isLoading={isSaving} leftIcon={<Save className="w-4 h-4" />}>
            {isEditMode ? 'Save Movie Changes' : 'Create Master Movie'}
          </Button>
        </div>
      </form>
    </div>
  );
};
