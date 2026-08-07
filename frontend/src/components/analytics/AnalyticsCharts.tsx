import React from 'react';
import {
  ResponsiveContainer,
  BarChart,
  Bar,
  XAxis,
  YAxis,
  Tooltip,
  PieChart,
  Pie,
  Cell,
  AreaChart,
  Area,
  CartesianGrid,
} from 'recharts';
import { AnalyticsSummary } from '../../types';
import { Card } from '../ui/Card';

export interface AnalyticsChartsProps {
  summary: AnalyticsSummary;
}

const COLORS = ['#f43f5e', '#a855f7', '#06b6d4', '#eab308', '#10b981'];

export const AnalyticsCharts: React.FC<AnalyticsChartsProps> = ({ summary }) => {
  return (
    <div className="space-y-6">
      {/* Overview Stat Widgets */}
      <div className="grid grid-cols-2 lg:grid-cols-4 gap-4">
        <Card className="p-4 bg-gradient-to-br from-slate-900 via-slate-900 to-rose-950/30 border-rose-500/20 text-left">
          <p className="text-xs font-bold text-slate-400 uppercase tracking-wider">Total Registered Users</p>
          <p className="text-3xl font-black text-rose-400 font-heading mt-1">{summary.total_users.toLocaleString()}</p>
          <p className="text-[11px] text-slate-400 mt-1">{summary.active_users_percentage}% active monthly</p>
        </Card>

        <Card className="p-4 bg-gradient-to-br from-slate-900 via-slate-900 to-purple-950/30 border-purple-500/20 text-left">
          <p className="text-xs font-bold text-slate-400 uppercase tracking-wider">Catalog Movies</p>
          <p className="text-3xl font-black text-purple-400 font-heading mt-1">{summary.total_movies.toLocaleString()}</p>
          <p className="text-[11px] text-slate-400 mt-1">Avg Rating: {summary.average_rating}★</p>
        </Card>

        <Card className="p-4 bg-gradient-to-br from-slate-900 via-slate-900 to-cyan-950/30 border-cyan-500/20 text-left">
          <p className="text-xs font-bold text-slate-400 uppercase tracking-wider">Platform Reviews</p>
          <p className="text-3xl font-black text-cyan-400 font-heading mt-1">{summary.total_reviews.toLocaleString()}</p>
          <p className="text-[11px] text-slate-400 mt-1">Top Genre: {summary.top_genre}</p>
        </Card>

        <Card className="p-4 bg-gradient-to-br from-slate-900 via-slate-900 to-amber-950/30 border-amber-500/20 text-left">
          <p className="text-xs font-bold text-slate-400 uppercase tracking-wider">Active Communities</p>
          <p className="text-3xl font-black text-amber-400 font-heading mt-1">{summary.total_communities}</p>
          <p className="text-[11px] text-slate-400 mt-1">Nolan Cinema #1</p>
        </Card>
      </div>

      {/* Chart Row 1: Monthly Engagement & Genre Distribution */}
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        {/* Monthly Activity Area Chart */}
        <Card className="lg:col-span-2 p-6 text-left flex flex-col justify-between">
          <div>
            <h3 className="font-heading font-bold text-lg text-slate-100 mb-1">Monthly Engagement Trends</h3>
            <p className="text-xs text-slate-400 mb-4">Views vs Reviews over time</p>
          </div>
          <div className="h-64 w-full">
            <ResponsiveContainer width="100%" height="100%">
              <AreaChart data={summary.monthly_activity} margin={{ top: 10, right: 10, left: -20, bottom: 0 }}>
                <defs>
                  <linearGradient id="colorViews" x1="0" y1="0" x2="0" y2="1">
                    <stop offset="5%" stopColor="#f43f5e" stopOpacity={0.4} />
                    <stop offset="95%" stopColor="#f43f5e" stopOpacity={0} />
                  </linearGradient>
                  <linearGradient id="colorReviews" x1="0" y1="0" x2="0" y2="1">
                    <stop offset="5%" stopColor="#06b6d4" stopOpacity={0.4} />
                    <stop offset="95%" stopColor="#06b6d4" stopOpacity={0} />
                  </linearGradient>
                </defs>
                <CartesianGrid strokeDasharray="3 3" stroke="#1e293b" />
                <XAxis dataKey="month" stroke="#64748b" fontSize={12} />
                <YAxis stroke="#64748b" fontSize={12} />
                <Tooltip
                  contentStyle={{ backgroundColor: '#0f172a', borderColor: '#334155', borderRadius: '0.75rem', color: '#f8fafc' }}
                />
                <Area type="monotone" dataKey="views" stroke="#f43f5e" fillOpacity={1} fill="url(#colorViews)" name="Movie Views" />
                <Area type="monotone" dataKey="reviews" stroke="#06b6d4" fillOpacity={1} fill="url(#colorReviews)" name="Reviews" />
              </AreaChart>
            </ResponsiveContainer>
          </div>
        </Card>

        {/* Genre Distribution Pie Chart */}
        <Card className="p-6 text-left flex flex-col justify-between">
          <div>
            <h3 className="font-heading font-bold text-lg text-slate-100 mb-1">Genre Preference Breakdown</h3>
            <p className="text-xs text-slate-400 mb-4">Distribution across movie catalog</p>
          </div>
          <div className="h-64 w-full relative flex items-center justify-center">
            <ResponsiveContainer width="100%" height="100%">
              <PieChart>
                <Pie
                  data={summary.genre_distribution}
                  cx="50%"
                  cy="50%"
                  innerRadius={60}
                  outerRadius={85}
                  paddingAngle={5}
                  dataKey="count"
                  nameKey="genre"
                >
                  {summary.genre_distribution.map((entry, index) => (
                    <Cell key={`cell-${index}`} fill={COLORS[index % COLORS.length]} />
                  ))}
                </Pie>
                <Tooltip
                  contentStyle={{ backgroundColor: '#0f172a', borderColor: '#334155', borderRadius: '0.75rem', color: '#f8fafc' }}
                />
              </PieChart>
            </ResponsiveContainer>
          </div>
          <div className="grid grid-cols-2 gap-2 pt-2 border-t border-slate-800 text-xs">
            {summary.genre_distribution.map((item, idx) => (
              <div key={item.genre} className="flex items-center gap-2">
                <span className="w-3 h-3 rounded-full" style={{ backgroundColor: COLORS[idx % COLORS.length] }} />
                <span className="text-slate-300 font-medium truncate">{item.genre} ({item.count})</span>
              </div>
            ))}
          </div>
        </Card>
      </div>

      {/* Chart Row 2: Ratings Distribution */}
      <Card className="p-6 text-left">
        <h3 className="font-heading font-bold text-lg text-slate-100 mb-1">Star Ratings Volume</h3>
        <p className="text-xs text-slate-400 mb-4">Total ratings logged per score tier</p>
        <div className="h-60 w-full">
          <ResponsiveContainer width="100%" height="100%">
            <BarChart data={summary.ratings_distribution} margin={{ top: 10, right: 10, left: -20, bottom: 0 }}>
              <CartesianGrid strokeDasharray="3 3" stroke="#1e293b" />
              <XAxis dataKey="rating" stroke="#64748b" fontSize={12} tickFormatter={(val) => `${val}★`} />
              <YAxis stroke="#64748b" fontSize={12} />
              <Tooltip
                contentStyle={{ backgroundColor: '#0f172a', borderColor: '#334155', borderRadius: '0.75rem', color: '#f8fafc' }}
              />
              <Bar dataKey="count" fill="#eab308" radius={[8, 8, 0, 0]} name="Log Count" />
            </BarChart>
          </ResponsiveContainer>
        </div>
      </Card>
    </div>
  );
};
