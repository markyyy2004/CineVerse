import React, { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import { MessageSquare, Trash2, Star, AlertCircle } from 'lucide-react';
import { Card } from '../../components/ui/Card';
import { Button } from '../../components/ui/Button';
import { Badge } from '../../components/ui/Badge';
import { Review } from '../../types';
import { adminService } from '../../services/adminService';

export const AdminReviewsPage: React.FC = () => {
  const [reviews, setReviews] = useState<Review[]>([]);
  const [isLoading, setIsLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    loadReviews();
  }, []);

  const loadReviews = async () => {
    setIsLoading(true);
    setError(null);
    try {
      const res = await adminService.getReviews({ page: 1, limit: 30 });
      if ((res.status === 'success' || res.success) && res.data) {
        setReviews(res.data);
      }
    } catch (err: any) {
      setError(err?.response?.data?.detail || 'Failed to load reviews.');
    } finally {
      setIsLoading(false);
    }
  };

  const handleDeleteReview = async (id: string) => {
    if (!confirm('Are you sure you want to delete this review?')) return;
    try {
      await adminService.deleteReview(id);
      loadReviews();
    } catch (err) {
      console.error('Failed to delete review:', err);
    }
  };

  return (
    <div className="space-y-6 text-left max-w-7xl mx-auto">
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-2xl sm:text-3xl font-black font-heading text-slate-100 flex items-center gap-2">
            <MessageSquare className="w-7 h-7 text-purple-400" />
            <span>Review & Content Moderation</span>
          </h1>
          <p className="text-xs text-slate-400">
            Inspect public reviews, remove inappropriate posts, and maintain platform quality
          </p>
        </div>
      </div>

      {/* Admin Sub-navigation Links */}
      <div className="flex items-center gap-2 overflow-x-auto pb-2 border-b border-slate-800">
        <Link to="/admin/dashboard" className="px-4 py-2 rounded-xl text-xs font-bold text-slate-400 hover:text-slate-100 hover:bg-slate-900 transition-colors">
          Dashboard
        </Link>
        <Link to="/admin/movies" className="px-4 py-2 rounded-xl text-xs font-bold text-slate-400 hover:text-slate-100 hover:bg-slate-900 transition-colors">
          Movie Catalog
        </Link>
        <Link to="/admin/users" className="px-4 py-2 rounded-xl text-xs font-bold text-slate-400 hover:text-slate-100 hover:bg-slate-900 transition-colors">
          Users
        </Link>
        <Link to="/admin/reviews" className="px-4 py-2 rounded-xl text-xs font-bold bg-rose-600/20 text-rose-400 border border-rose-500/30">
          Reviews
        </Link>
        <Link to="/admin/analytics" className="px-4 py-2 rounded-xl text-xs font-bold text-slate-400 hover:text-slate-100 hover:bg-slate-900 transition-colors">
          Analytics
        </Link>
        <Link to="/admin/logs" className="px-4 py-2 rounded-xl text-xs font-bold text-slate-400 hover:text-slate-100 hover:bg-slate-900 transition-colors">
          Audit Logs
        </Link>
      </div>

      {error && (
        <div className="p-4 bg-red-950/80 border border-red-500/40 rounded-2xl text-xs text-red-300 flex items-center gap-2">
          <AlertCircle className="w-4 h-4 text-red-400 shrink-0" />
          <span>{error}</span>
        </div>
      )}

      {isLoading ? (
        <div className="py-20 text-center text-slate-400 font-bold">
          Loading reviews for moderation...
        </div>
      ) : reviews.length > 0 ? (
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          {reviews.map((r: any) => (
            <Card key={r.id} className="p-5 space-y-3 relative flex flex-col justify-between">
              <div className="space-y-2">
                <div className="flex items-center justify-between">
                  <span className="font-bold text-slate-200 text-xs">
                    @{r.author_username || r.user_id} on <span className="text-rose-400">{r.movie_title || r.movie_id}</span>
                  </span>
                  <Badge variant="gold" className="text-[10px]">
                    <Star className="w-3 h-3 fill-amber-400" /> {r.rating || 5.0} ★
                  </Badge>
                </div>
                <p className="text-xs text-slate-300 italic">"{r.review_text}"</p>
              </div>

              <div className="pt-3 border-t border-slate-800 flex items-center justify-between text-[11px] text-slate-500">
                <span>Timestamp: {r.timestamp || '2026-08-09'}</span>
                <Button
                  size="sm"
                  variant="danger"
                  onClick={() => handleDeleteReview(r.id)}
                  leftIcon={<Trash2 className="w-3.5 h-3.5" />}
                >
                  Delete Review
                </Button>
              </div>
            </Card>
          ))}
        </div>
      ) : (
        <Card className="p-8 text-center text-slate-500 text-xs font-semibold">
          No reviews available for moderation.
        </Card>
      )}
    </div>
  );
};
