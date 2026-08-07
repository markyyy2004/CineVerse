import React from 'react';
import { Film, Heart, Globe, ShieldCheck } from 'lucide-react';
import { Badge } from '../ui/Badge';

export const Footer: React.FC = () => {
  return (
    <footer className="w-full bg-slate-950 border-t border-slate-900 px-6 py-8 mt-16 text-slate-400">
      <div className="max-w-7xl mx-auto flex flex-col md:flex-row items-center justify-between gap-6">
        <div className="flex items-center gap-3">
          <div className="w-8 h-8 rounded-lg bg-rose-600 flex items-center justify-center text-white font-bold">
            <Film className="w-4 h-4" />
          </div>
          <span className="font-heading font-black text-lg text-slate-200 tracking-wider">
            CINE<span className="text-rose-500">VERSE</span>
          </span>
          <Badge variant="rose">v1.0.0 Phase 13</Badge>
        </div>

        <div className="flex flex-wrap items-center gap-4 text-xs font-semibold">
          <span className="flex items-center gap-1.5 text-slate-300">
            <ShieldCheck className="w-4 h-4 text-emerald-400" />
            FastAPI Backend Integrated
          </span>
          <span className="flex items-center gap-1.5 text-slate-300">
            <Globe className="w-4 h-4 text-cyan-400" />
            TanStack Query + Zustand State
          </span>
        </div>

        <div className="flex items-center gap-2 text-xs text-slate-500">
          <span>Crafted with</span>
          <Heart className="w-3.5 h-3.5 text-rose-500 fill-rose-500" />
          <span>for Cinema Lovers</span>
        </div>
      </div>
    </footer>
  );
};
