import React from 'react';
import { NavLink } from 'react-router-dom';
import { LayoutDashboard, Film, Compass, Users, BarChart3, Search, Settings, Heart, Home, X, ShieldCheck } from 'lucide-react';
import { useAuthStore } from '../../store/useAuthStore';
import { useMovieStore } from '../../store/useMovieStore';
import { cn } from '../../utils/cn';

export interface SidebarProps {
  isOpen?: boolean;
  onClose?: () => void;
}

export const Sidebar: React.FC<SidebarProps> = ({ isOpen = false, onClose }) => {
  const { isAuthenticated, user } = useAuthStore();
  const { watchlist } = useMovieStore();
  const isAdmin = user?.role?.toUpperCase() === 'ADMIN';

  const navItems = [
    { label: 'Home', path: '/', icon: Home, public: true },
    ...(isAdmin ? [{ label: 'Admin Panel', path: '/admin/dashboard', icon: ShieldCheck, public: false, adminOnly: true }] : []),
    { label: 'Dashboard', path: '/dashboard', icon: LayoutDashboard, public: false },
    { label: 'Movies', path: '/movies', icon: Film, public: true },
    { label: 'Recommendations', path: '/recommendations', icon: Compass, public: false },
    { label: 'My Watchlist', path: '/watchlist', icon: Heart, public: false },
    { label: 'Communities', path: '/communities', icon: Users, public: false },
    { label: 'Search', path: '/search', icon: Search, public: true },
    { label: 'Analytics', path: '/analytics', icon: BarChart3, public: false },
    { label: 'Settings', path: '/settings', icon: Settings, public: true },
  ];


  return (
    <>
      {/* Mobile Backdrop */}
      {isOpen && (
        <div
          onClick={onClose}
          className="fixed inset-0 z-40 bg-slate-950/80 backdrop-blur-sm lg:hidden"
        />
      )}

      <aside
        className={cn(
          'fixed lg:sticky top-0 left-0 z-40 h-screen w-64 bg-slate-950/95 lg:bg-slate-950/50 border-r border-slate-800/80 p-4 flex flex-col justify-between transition-transform duration-300 backdrop-blur-xl',
          isOpen ? 'translate-x-0' : '-translate-x-full lg:translate-x-0'
        )}
      >
        <div>
          {/* Mobile close button */}
          <div className="flex items-center justify-between lg:hidden mb-4">
            <span className="font-heading font-bold text-lg text-slate-100">Navigation</span>
            <button onClick={onClose} className="p-1 text-slate-400 hover:text-white rounded-lg">
              <X className="w-5 h-5" />
            </button>
          </div>

          <div className="mb-6 px-3 py-2 bg-gradient-to-r from-rose-950/40 via-slate-900 to-purple-950/30 rounded-2xl border border-rose-500/20">
            <p className="text-xs uppercase tracking-wider font-semibold text-rose-400">CineVerse Platform</p>
            <p className="text-xs text-slate-400 font-medium mt-0.5">Discover Movies You'll Love</p>
          </div>


          <nav className="space-y-1.5">
            {navItems.map((item) => {
              if (!item.public && !isAuthenticated) return null;
              const Icon = item.icon;
              return (
                <NavLink
                  key={item.path}
                  to={item.path}
                  onClick={onClose}
                  className={({ isActive }) =>
                    cn(
                      'flex items-center gap-3 px-3.5 py-2.5 rounded-xl text-sm font-semibold transition-all duration-200 group',
                      isActive
                        ? 'bg-rose-600/15 text-rose-400 border border-rose-500/30 shadow-md shadow-rose-950/40'
                        : 'text-slate-400 hover:text-slate-100 hover:bg-slate-900'
                    )
                  }
                >
                  <Icon className="w-4 h-4 transition-transform duration-200 group-hover:scale-110" />
                  <span className="flex-1">{item.label}</span>
                </NavLink>
              );
            })}
          </nav>
        </div>

        {/* Watchlist Counter */}
        {isAuthenticated && (
          <NavLink
            to="/watchlist"
            onClick={onClose}
            className="p-3 bg-slate-900/90 hover:bg-slate-900 border border-slate-800 rounded-2xl flex items-center justify-between transition-colors group cursor-pointer"
          >
            <div className="flex items-center gap-2.5">
              <div className="w-8 h-8 rounded-lg bg-rose-500/20 text-rose-400 flex items-center justify-center group-hover:scale-110 transition-transform">
                <Heart className="w-4 h-4 fill-rose-500/30" />
              </div>
              <div className="text-left">
                <p className="text-xs font-bold text-slate-200 group-hover:text-rose-400 transition-colors">Watchlist</p>
                <p className="text-[10px] text-slate-400">{watchlist.length} saved movies</p>
              </div>
            </div>
            <span className="text-xs font-black text-rose-400 bg-rose-500/15 px-2 py-0.5 rounded-full border border-rose-500/30">
              {watchlist.length}
            </span>
          </NavLink>
        )}
      </aside>
    </>
  );
};
