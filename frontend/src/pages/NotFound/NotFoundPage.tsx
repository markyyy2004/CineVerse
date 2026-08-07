import React from 'react';
import { Link } from 'react-router-dom';
import { Film, Home, ArrowLeft } from 'lucide-react';
import { Button } from '../../components/ui/Button';

export const NotFoundPage: React.FC = () => {
  return (
    <div className="min-h-[60vh] flex flex-col items-center justify-center text-center space-y-6 p-8">
      <div className="w-20 h-20 rounded-3xl bg-gradient-to-br from-rose-600 to-purple-800 text-white flex items-center justify-center shadow-2xl shadow-rose-600/30">
        <Film className="w-10 h-10" />
      </div>
      <h1 className="text-6xl font-black font-heading text-slate-100">404</h1>
      <h2 className="text-2xl font-bold font-heading text-slate-200">Frame Not Found</h2>
      <p className="text-sm text-slate-400 max-w-md">
        The scene or page you are looking for has been cut from the final reel or moved to another reel.
      </p>

      <div className="flex items-center gap-4 pt-4">
        <Link to="/">
          <Button variant="primary" leftIcon={<Home className="w-4 h-4" />}>
            Back to Home Page
          </Button>
        </Link>
        <Link to="/movies">
          <Button variant="outline" leftIcon={<Film className="w-4 h-4" />}>
            Browse Movies
          </Button>
        </Link>
      </div>
    </div>
  );
};
