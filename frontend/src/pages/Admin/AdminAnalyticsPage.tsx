import React, { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import { BarChart3, Activity, Users, Film, Star, MessageSquare } from 'lucide-react';
import { Card } from '../../components/ui/Card';
import { adminService } from '../../services/adminService';

export const AdminAnalyticsPage: React.FC = () => {
  const [analytics, setAnalytics] = useState<any>(null);
  const [isLoading, setIsLoading] = useState(true);

  useEffect(() => {
    adminService
      .getAnalytics()
      .then((res) => {
        if (res.data) setAnalytics(res.data);
      })
      .finally(() => setIsLoading(false));
  }, []);

  return (
    <div className="space-y-6 text-left max-w-7xl mx-auto">
      <div>
        <h1 className="text-2xl sm:text-3xl font-black font-heading text-slate-100 flex items-center gap-2">
          <BarChart3 className="w-7 h-7 text-emerald-400" />
          <span>Admin Analytics & System BI</span>
        </h1>
        <p className="text-xs text-slate-400">
          Database counts, user engagement metrics, and system telemetry
        </p>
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
        <Link to="/admin/reviews" className="px-4 py-2 rounded-xl text-xs font-bold text-slate-400 hover:text-slate-100 hover:bg-slate-900 transition-colors">
          Reviews
        </Link>
        <Link to="/admin/analytics" className="px-4 py-2 rounded-xl text-xs font-bold bg-rose-600/20 text-rose-400 border border-rose-500/30">
          Analytics
        </Link>
        <Link to="/admin/logs" className="px-4 py-2 rounded-xl text-xs font-bold text-slate-400 hover:text-slate-100 hover:bg-slate-900 transition-colors">
          Audit Logs
        </Link>
      </div>

      {isLoading || !analytics ? (
        <div className="py-20 text-center text-slate-400 font-bold">
          Loading Analytics...
        </div>
      ) : (
        <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
          <Card className="p-6 space-y-2">
            <p className="text-xs text-slate-400 uppercase tracking-wider font-bold">Total Platform Users</p>
            <p className="text-3xl font-black text-slate-100 font-heading">{analytics.total_users}</p>
            <p className="text-[11px] text-emerald-400 font-semibold">{analytics.active_users} active accounts</p>
          </Card>

          <Card className="p-6 space-y-2">
            <p className="text-xs text-slate-400 uppercase tracking-wider font-bold">Catalog Movies</p>
            <p className="text-3xl font-black text-rose-400 font-heading">{analytics.total_movies}</p>
            <p className="text-[11px] text-slate-400 font-semibold">Source of truth entries</p>
          </Card>

          <Card className="p-6 space-y-2">
            <p className="text-xs text-slate-400 uppercase tracking-wider font-bold">User Engagement</p>
            <p className="text-3xl font-black text-amber-400 font-heading">{analytics.total_ratings}</p>
            <p className="text-[11px] text-slate-400 font-semibold">Logged ratings | {analytics.total_reviews} reviews</p>
          </Card>
        </div>
      )}
    </div>
  );
};
