import React, { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import { Shield, Clock, Activity } from 'lucide-react';
import { Card } from '../../components/ui/Card';
import { Badge } from '../../components/ui/Badge';
import { adminService } from '../../services/adminService';

export const AdminLogsPage: React.FC = () => {
  const [logs, setLogs] = useState<any[]>([]);
  const [isLoading, setIsLoading] = useState(true);

  useEffect(() => {
    adminService
      .getLogs({ limit: 50, offset: 0 })
      .then((res) => {
        if (res.data) setLogs(res.data);
      })
      .finally(() => setIsLoading(false));
  }, []);

  return (
    <div className="space-y-6 text-left max-w-7xl mx-auto">
      <div>
        <h1 className="text-2xl sm:text-3xl font-black font-heading text-slate-100 flex items-center gap-2">
          <Clock className="w-7 h-7 text-amber-400" />
          <span>Admin Activity Audit Log Trail</span>
        </h1>
        <p className="text-xs text-slate-400">
          Immutable audit record of administrator CRUD actions, user moderation, and catalog edits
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
        <Link to="/admin/analytics" className="px-4 py-2 rounded-xl text-xs font-bold text-slate-400 hover:text-slate-100 hover:bg-slate-900 transition-colors">
          Analytics
        </Link>
        <Link to="/admin/logs" className="px-4 py-2 rounded-xl text-xs font-bold bg-rose-600/20 text-rose-400 border border-rose-500/30">
          Audit Logs
        </Link>
      </div>

      <Card className="p-6 space-y-4">
        {isLoading ? (
          <div className="py-12 text-center text-slate-400 font-bold text-xs">
            Loading audit logs...
          </div>
        ) : logs.length > 0 ? (
          <div className="divide-y divide-slate-800/60">
            {logs.map((l) => (
              <div key={l.id} className="py-3.5 flex items-center justify-between text-xs">
                <div className="space-y-1">
                  <div className="flex items-center gap-2">
                    <Badge variant="gold" className="text-[10px] font-black uppercase">
                      {l.action}
                    </Badge>
                    <span className="font-bold text-slate-200">
                      {l.target_entity} {l.target_id ? `#${l.target_id}` : ''}
                    </span>
                  </div>
                  <p className="text-[11px] text-slate-400">
                    Administrator <span className="text-slate-200 font-semibold">@{l.admin_username || l.admin_id}</span>
                  </p>
                  {l.details && (
                    <p className="text-[10px] font-mono text-slate-500 bg-slate-950 p-1.5 rounded-lg border border-slate-800">
                      {l.details}
                    </p>
                  )}
                </div>
                <span className="text-[10px] text-slate-500">{l.created_at}</span>
              </div>
            ))}
          </div>
        ) : (
          <p className="py-8 text-center text-xs text-slate-500">No activity log entries found.</p>
        )}
      </Card>
    </div>
  );
};
