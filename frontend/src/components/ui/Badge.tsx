import React from 'react';
import { cn } from '../../utils/cn';

export interface BadgeProps extends React.HTMLAttributes<HTMLSpanElement> {
  variant?: 'rose' | 'slate' | 'gold' | 'cyan' | 'outline' | 'green' | 'purple' | 'secondary';
}

export const Badge: React.FC<BadgeProps> = ({ children, className, variant = 'rose', ...props }) => {
  const variants = {
    rose: 'bg-rose-500/15 text-rose-400 border border-rose-500/30',
    slate: 'bg-slate-800/80 text-slate-300 border border-slate-700',
    gold: 'bg-amber-500/15 text-amber-400 border border-amber-500/30',
    cyan: 'bg-cyan-500/15 text-cyan-400 border border-cyan-500/30',
    green: 'bg-emerald-500/15 text-emerald-400 border border-emerald-500/30',
    purple: 'bg-purple-500/15 text-purple-400 border border-purple-500/30',
    secondary: 'bg-slate-800/80 text-slate-300 border border-slate-700',
    outline: 'bg-transparent text-slate-400 border border-slate-700',
  };


  return (
    <span
      className={cn(
        'inline-flex items-center gap-1 text-xs font-semibold px-2.5 py-0.5 rounded-full transition-all duration-200 select-none',
        variants[variant],
        className
      )}
      {...props}
    >
      {children}
    </span>
  );
};
