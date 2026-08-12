import React, { useState } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { Film, LogIn, Lock, User as UserIcon, AlertCircle } from 'lucide-react';
import { Button } from '../../components/ui/Button';
import { Input } from '../../components/ui/Input';
import { Card } from '../../components/ui/Card';
import { useAuthStore } from '../../store/useAuthStore';

export const LoginPage: React.FC = () => {
  const { login, isLoading, error } = useAuthStore();
  const navigate = useNavigate();
  const [username, setUsername] = useState('tonystark');
  const [password, setPassword] = useState('password123');

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!username.trim()) return;
    const success = await login({ username, password });
    if (success) {
      const loggedInUser = useAuthStore.getState().user;
      if (loggedInUser?.role?.toUpperCase() === 'ADMIN') {
        navigate('/admin/dashboard');
      } else {
        navigate('/dashboard');
      }
    }
  };


  return (
    <div className="min-h-[75vh] flex items-center justify-center py-12 px-4">
      <Card className="w-full max-w-md p-8 text-left space-y-6 bg-slate-900/90 border-slate-800 shadow-2xl">
        <div className="text-center space-y-2">
          <div className="w-12 h-12 rounded-2xl bg-gradient-to-br from-rose-600 to-purple-700 flex items-center justify-center mx-auto shadow-lg shadow-rose-600/30">
            <Film className="w-6 h-6 text-white" />
          </div>
          <h2 className="text-2xl font-bold font-heading text-slate-100">Welcome back to CineVerse</h2>
          <p className="text-xs text-slate-400">Enter your credentials to access your dashboard</p>
        </div>

        {error && (
          <div className="p-3 bg-red-950/80 border border-red-500/40 rounded-xl text-xs text-red-300 flex items-center gap-2">
            <AlertCircle className="w-4 h-4 text-red-400 shrink-0" />
            <span>{error}</span>
          </div>
        )}

        <form onSubmit={handleSubmit} className="space-y-4">
          <Input
            label="Username"
            type="text"
            value={username}
            onChange={(e) => setUsername(e.target.value)}
            placeholder="e.g. tonystark"
            leftIcon={<UserIcon className="w-4 h-4 text-slate-400" />}
            required
          />

          <div>
            <div className="flex items-center justify-between mb-1">
              <label className="text-xs font-semibold uppercase tracking-wider text-slate-300">Password</label>
              <Link to="/forgot-password" className="text-xs text-rose-400 hover:underline">
                Forgot password?
              </Link>
            </div>
            <Input
              type="password"
              value={password}
              onChange={(e) => setPassword(e.target.value)}
              placeholder="••••••••"
              leftIcon={<Lock className="w-4 h-4 text-slate-400" />}
              required
            />
          </div>

          <Button
            type="submit"
            variant="primary"
            size="lg"
            className="w-full"
            isLoading={isLoading}
            leftIcon={<LogIn className="w-5 h-5" />}
          >
            Sign In to CineVerse
          </Button>
        </form>

        <div className="pt-4 border-t border-slate-800 text-center text-xs text-slate-400">
          Don't have a CineVerse account yet?{' '}
          <Link to="/register" className="font-bold text-rose-400 hover:underline">
            Register here
          </Link>
        </div>
      </Card>
    </div>
  );
};
