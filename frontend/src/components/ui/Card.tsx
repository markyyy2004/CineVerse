import React from 'react';
import { cn } from '../../utils/cn';

export interface CardProps extends React.HTMLAttributes<HTMLDivElement> {
  hoverEffect?: boolean;
}

export const Card: React.FC<CardProps> = ({ children, className, hoverEffect = false, ...props }) => {
  return (
    <div
      className={cn(
        'bg-slate-900/80 border border-slate-800 rounded-2xl p-5 shadow-xl transition-all duration-300 backdrop-blur-md',
        hoverEffect && 'hover:border-rose-500/40 hover:shadow-2xl hover:shadow-rose-950/20 hover:-translate-y-1',
        className
      )}
      {...props}
    >
      {children}
    </div>
  );
};
