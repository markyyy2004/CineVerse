import React, { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import { Film, Users, Star, MessageSquare, Plus, Activity, AlertTriangle, Play, Shield, TrendingUp } from 'lucide-react';
import { Card } from '../../components/ui/Card';
import { Button } from '../../components/ui/Button';
import { Badge } from '../../components/ui/Badge';
import { adminService, AdminDashboardData } from '../../services/adminService';

export const AdminDashboardPage: React.FC = () => {
  const [data, setData] = useState<AdminDashboardData | null>(null);
  const [isLoading, setIsLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [errorStatus, setErrorStatus] = useState<number | null>(null);

  useEffect(() => {
    loadDashboard();
  }, []);


  const loadDashboard = async () => {
    setIsLoading(true);
    setError(null);
    setErrorStatus(null);
    try {
      const res = await adminService.getDashboard();
      if ((res.status === 'success' || res.success) && res.data) {
        setData(res.data);
      } else {
        setError(res.message || 'Failed to load admin dashboard data');
      }
    } catch (err: any) {
      const status = err?.response?.status;
      setErrorStatus(status || null);
      if (status === 401) {
        setError('Authentication required. Please log in with your administrator account.');
      } else if (status === 403) {
        setError('Access forbidden. Administrator privileges are required to access this resource.');
      } else if (status === 404) {
        setError('Unable to retrieve administrative data right now. Please try again later.');
      } else {
        setError('Something went wrong while loading administrative data. Please try again.');
      }
    } finally {
      setIsLoading(false);
    }
  };

  if (isLoading) {
    return (
      <div className="py-20 text-center text-slate-400">
        <p className="text-lg font-bold">Loading Admin Panel...</p>
      </div>
    );
  }

  if (error || !data) {
    const errorTitle =
      errorStatus === 401
        ? 'Authentication Required'
        : errorStatus === 403
        ? 'Admin Authorization Forbidden'
        : errorStatus === 404
        ? 'Service Unavailable'
        : 'Something went wrong.';

    return (
      <div className="p-8 max-w-lg mx-auto text-center space-y-4">
        <div className="w-16 h-16 rounded-full bg-red-950/80 text-red-400 flex items-center justify-center mx-auto border border-red-500/30">
          <AlertTriangle className="w-8 h-8" />
        </div>
        <h2 className="text-2xl font-bold text-slate-100">{errorTitle}</h2>
        <p className="text-sm text-slate-400">{error || 'You are not authorized to view the admin dashboard.'}</p>
        <div className="flex items-center justify-center gap-3 pt-2">
          <Link to="/login">
            <Button variant="secondary" size="sm">Sign In as Admin</Button>
          </Link>
          <Link to="/">
            <Button variant="primary" size="sm">Return to Home</Button>
          </Link>
        </div>
      </div>
    );
  }


  const { analytics, recent_logs } = data;

  const statCards = [
    { label: 'Master Catalog Movies', val: analytics.total_movies, icon: Film, color: 'text-rose-400', bg: 'bg-rose-500/10' },
    { label: 'Platform Users', val: analytics.total_users, icon: Users, color: 'text-blue-400', bg: 'bg-blue-500/10' },
    { label: 'User Ratings Logged', val: analytics.total_ratings, icon: Star, color: 'text-amber-400', bg: 'bg-amber-500/10' },
    { label: 'Written Reviews', val: analytics.total_reviews, icon: MessageSquare, color: 'text-purple-400', bg: 'bg-purple-500/10' },
  ];

  return (
    <div className="space-y-8 text-left max-w-7xl mx-auto">
      {/* Header Banner */}
      <div className="flex flex-col sm:flex-row items-start sm:items-center justify-between gap-4 bg-gradient-to-r from-slate-900 via-slate-900/90 to-rose-950/40 p-6 rounded-3xl border border-slate-800 shadow-xl">
        <div className="space-y-1">
          <div className="flex items-center gap-2">
            <Shield className="w-6 h-6 text-amber-400" />
            <h1 className="text-2xl sm:text-3xl font-black font-heading text-slate-100">
              CineVerse Administrator Control Panel
            </h1>
          </div>
          <p className="text-xs text-slate-400">
            Source of Truth Catalog Control & Platform Governance System
          </p>
        </div>

        <div className="flex items-center gap-3">
          <Link to="/admin/movies/new">
            <Button variant="primary" leftIcon={<Plus className="w-4 h-4" />}>
              Add New Movie
            </Button>
          </Link>
        </div>
      </div>

      {/* Admin Sub-navigation Links */}
      <div className="flex items-center gap-2 overflow-x-auto pb-2 border-b border-slate-800">
        <Link to="/admin/dashboard" className="px-4 py-2 rounded-xl text-xs font-bold bg-rose-600/20 text-rose-400 border border-rose-500/30">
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
        <Link to="/admin/analytics" className="px-4 py-2 rounded-xl text-xs font-bold text-slate-400 hover:text-slate-100 hover:bg-slate-900 transition-colors">
          Analytics
        </Link>
        <Link to="/admin/logs" className="px-4 py-2 rounded-xl text-xs font-bold text-slate-400 hover:text-slate-100 hover:bg-slate-900 transition-colors">
          Audit Logs
        </Link>
      </div>

      {/* Top Metrics Stats Grid */}
      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
        {statCards.map((st) => {
          const Icon = st.icon;
          return (
            <Card key={st.label} className="p-5 flex items-center justify-between">
              <div className="space-y-1">
                <p className="text-xs text-slate-400 font-semibold">{st.label}</p>
                <p className="text-2xl font-black text-slate-100 font-heading">{st.val.toLocaleString()}</p>
              </div>
              <div className={`w-12 h-12 rounded-2xl ${st.bg} ${st.color} flex items-center justify-center`}>
                <Icon className="w-6 h-6" />
              </div>
            </Card>
          );
        })}
      </div>

      {/* Main Content Grid: Quick Actions & Recent Activity Log */}
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
        {/* Left Column: Catalog & Moderation Quick Actions */}
        <div className="space-y-6 lg:col-span-1">
          <Card className="p-6 space-y-4">
            <h3 className="text-lg font-bold font-heading text-slate-100 flex items-center gap-2">
              <Activity className="w-5 h-5 text-rose-500" />
              <span>Catalog Operations</span>
            </h3>

            <div className="space-y-3">
              <Link to="/admin/movies/new" className="block">
                <div className="p-3 bg-slate-950 border border-slate-800 rounded-2xl hover:border-rose-500/40 transition-colors flex items-center gap-3">
                  <div className="w-9 h-9 rounded-xl bg-rose-500/20 text-rose-400 flex items-center justify-center">
                    <Plus className="w-4 h-4" />
                  </div>
                  <div>
                    <h4 className="text-sm font-bold text-slate-200">Add New Movie</h4>
                    <p className="text-[11px] text-slate-400">Insert movie, poster, trailer & IMDb rating</p>
                  </div>
                </div>
              </Link>

              <Link to="/admin/movies" className="block">
                <div className="p-3 bg-slate-950 border border-slate-800 rounded-2xl hover:border-blue-500/40 transition-colors flex items-center gap-3">
                  <div className="w-9 h-9 rounded-xl bg-blue-500/20 text-blue-400 flex items-center justify-center">
                    <Film className="w-4 h-4" />
                  </div>
                  <div>
                    <h4 className="text-sm font-bold text-slate-200">Manage Master Catalog</h4>
                    <p className="text-[11px] text-slate-400">Edit metadata, set trending & featured status</p>
                  </div>
                </div>
              </Link>

              <Link to="/admin/users" className="block">
                <div className="p-3 bg-slate-950 border border-slate-800 rounded-2xl hover:border-purple-500/40 transition-colors flex items-center gap-3">
                  <div className="w-9 h-9 rounded-xl bg-purple-500/20 text-purple-400 flex items-center justify-center">
                    <Users className="w-4 h-4" />
                  </div>
                  <div>
                    <h4 className="text-sm font-bold text-slate-200">Moderate Platform Users</h4>
                    <p className="text-[11px] text-slate-400">Deactivate or inspect user activity</p>
                  </div>
                </div>
              </Link>
            </div>
          </Card>
        </div>

        {/* Right Column: Recent Admin Activity Audit Trail */}
        <div className="lg:col-span-2 space-y-4">
          <div className="flex items-center justify-between">
            <h3 className="text-lg font-bold font-heading text-slate-100 flex items-center gap-2">
              <TrendingUp className="w-5 h-5 text-amber-400" />
              <span>Recent Audit Trail Logs</span>
            </h3>
            <Link to="/admin/logs" className="text-xs text-rose-400 font-semibold hover:underline">
              View All Logs →
            </Link>
          </div>

          <Card className="p-4 divide-y divide-slate-800/60">
            {recent_logs && recent_logs.length > 0 ? (
              recent_logs.map((log: any) => (
                <div key={log.id} className="py-3 flex items-center justify-between text-xs">
                  <div className="space-y-0.5">
                    <div className="flex items-center gap-2">
                      <Badge variant="outline" className="text-[10px] uppercase font-bold text-amber-400 border-amber-500/30">
                        {log.action}
                      </Badge>
                      <span className="font-bold text-slate-200">{log.target_entity} #{log.target_id || ''}</span>
                    </div>
                    <p className="text-[11px] text-slate-400">
                      By admin <span className="text-slate-300 font-medium">@{log.admin_username || log.admin_id}</span>
                    </p>
                  </div>
                  <span className="text-[10px] text-slate-500">{log.created_at}</span>
                </div>
              ))
            ) : (
              <p className="py-8 text-center text-xs text-slate-500">No activity log entries recorded yet.</p>
            )}
          </Card>
        </div>
      </div>
    </div>
  );
};
