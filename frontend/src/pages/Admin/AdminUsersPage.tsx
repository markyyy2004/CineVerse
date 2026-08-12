import React, { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import { Users, Search, Shield, UserCheck, UserX, AlertCircle } from 'lucide-react';
import { Card } from '../../components/ui/Card';
import { Button } from '../../components/ui/Button';
import { Badge } from '../../components/ui/Badge';
import { Input } from '../../components/ui/Input';
import { User } from '../../types';
import { adminService } from '../../services/adminService';

export const AdminUsersPage: React.FC = () => {
  const [users, setUsers] = useState<User[]>([]);
  const [isLoading, setIsLoading] = useState(true);
  const [search, setSearch] = useState('');
  const [page, setPage] = useState(1);
  const [totalItems, setTotalItems] = useState(0);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    loadUsers();
  }, [page, search]);

  const loadUsers = async () => {
    setIsLoading(true);
    setError(null);
    try {
      const res = await adminService.getUsers({ page, limit: 15, search });
      if ((res.status === 'success' || res.success) && res.data) {
        setUsers(res.data);
        setTotalItems(res.total_items || res.data.length);
      }
    } catch (err: any) {
      setError(err?.response?.data?.detail || 'Failed to load user accounts.');
    } finally {
      setIsLoading(false);
    }
  };

  const handleToggleStatus = async (user: User) => {
    const newStatus = !(user.is_active ?? true);
    try {
      await adminService.updateUserStatus(user.id, newStatus);
      loadUsers();
    } catch (err: any) {
      alert(err?.response?.data?.detail || 'Could not update user status.');
    }
  };

  return (
    <div className="space-y-6 text-left max-w-7xl mx-auto">
      {/* Top Header */}
      <div className="flex flex-col sm:flex-row items-start sm:items-center justify-between gap-4">
        <div>
          <h1 className="text-2xl sm:text-3xl font-black font-heading text-slate-100 flex items-center gap-2">
            <Users className="w-7 h-7 text-blue-400" />
            <span>Platform User Moderation</span>
          </h1>
          <p className="text-xs text-slate-400">
            Inspect user handles, roles, registration dates, and account status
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
        <Link to="/admin/users" className="px-4 py-2 rounded-xl text-xs font-bold bg-rose-600/20 text-rose-400 border border-rose-500/30">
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

      {error && (
        <div className="p-4 bg-red-950/80 border border-red-500/40 rounded-2xl text-xs text-red-300 flex items-center gap-2">
          <AlertCircle className="w-4 h-4 text-red-400 shrink-0" />
          <span>{error}</span>
        </div>
      )}

      {/* Filter / Search Bar */}
      <Card className="p-4 flex items-center justify-between gap-4">
        <div className="flex-1 max-w-md">
          <Input
            placeholder="Search users by handle, full name, or email..."
            value={search}
            onChange={(e) => {
              setSearch(e.target.value);
              setPage(1);
            }}
            leftIcon={<Search className="w-4 h-4 text-slate-400" />}
          />
        </div>
        <p className="text-xs font-semibold text-slate-400">Total Registered: {totalItems} users</p>
      </Card>

      {/* Users Table */}
      <Card className="overflow-hidden border border-slate-800">
        <div className="overflow-x-auto">
          <table className="w-full text-left text-xs border-collapse">
            <thead>
              <tr className="bg-slate-950/80 border-b border-slate-800 text-slate-400 uppercase font-bold tracking-wider">
                <th className="py-3.5 px-4">User</th>
                <th className="py-3.5 px-4">Email</th>
                <th className="py-3.5 px-4">Role</th>
                <th className="py-3.5 px-4">Account Status</th>
                <th className="py-3.5 px-4">Join Date</th>
                <th className="py-3.5 px-4 text-right">Actions</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-slate-800/60 font-medium">
              {isLoading ? (
                <tr>
                  <td colSpan={6} className="py-8 text-center text-slate-500">
                    Loading users list...
                  </td>
                </tr>
              ) : users.length > 0 ? (
                users.map((u) => {
                  const isAdminRole = u.role?.toUpperCase() === 'ADMIN';
                  const isActive = Boolean(u.is_active ?? true);


                  return (
                    <tr key={u.id} className="hover:bg-slate-900/60 transition-colors">
                      <td className="py-3 px-4 flex items-center gap-3">
                        <div className="w-8 h-8 rounded-full bg-slate-800 text-slate-200 font-bold flex items-center justify-center border border-slate-700">
                          {u.username[0]?.toUpperCase()}
                        </div>
                        <div>
                          <p className="font-bold text-slate-100 text-sm">@{u.username}</p>
                          <p className="text-[11px] text-slate-400">{u.full_name}</p>
                        </div>
                      </td>
                      <td className="py-3 px-4 text-slate-300">{u.email || 'N/A'}</td>
                      <td className="py-3 px-4">
                        {isAdminRole ? (
                          <Badge variant="gold" className="text-[10px] font-black uppercase tracking-wider">
                            <Shield className="w-3 h-3 text-amber-400" /> ADMIN
                          </Badge>
                        ) : (
                          <Badge variant="secondary" className="text-[10px] font-semibold">
                            USER
                          </Badge>
                        )}
                      </td>
                      <td className="py-3 px-4">
                        {isActive ? (
                          <span className="inline-flex items-center gap-1 font-bold text-emerald-400 bg-emerald-500/10 px-2 py-0.5 rounded-full border border-emerald-500/20">
                            Active
                          </span>
                        ) : (
                          <span className="inline-flex items-center gap-1 font-bold text-red-400 bg-red-500/10 px-2 py-0.5 rounded-full border border-red-500/20">
                            Deactivated
                          </span>
                        )}
                      </td>
                      <td className="py-3 px-4 text-slate-400">{u.created_at?.split('T')[0] || u.created_at || '2026-08-09'}</td>
                      <td className="py-3 px-4 text-right">
                        {!isAdminRole ? (
                          <Button
                            size="sm"
                            variant={isActive ? 'danger' : 'outline'}
                            onClick={() => handleToggleStatus(u)}
                            leftIcon={isActive ? <UserX className="w-3.5 h-3.5" /> : <UserCheck className="w-3.5 h-3.5" />}
                          >
                            {isActive ? 'Deactivate' : 'Reactivate'}
                          </Button>
                        ) : (
                          <span className="text-[11px] text-slate-500 italic">Owner Admin</span>
                        )}
                      </td>
                    </tr>
                  );
                })
              ) : (
                <tr>
                  <td colSpan={6} className="py-8 text-center text-slate-500">
                    No users found matching query.
                  </td>
                </tr>
              )}
            </tbody>
          </table>
        </div>
      </Card>
    </div>
  );
};
