import React, { useState } from 'react';
import { Settings, User as UserIcon, Sun, Moon, Bell, Shield, Save } from 'lucide-react';
import { useAuthStore } from '../../store/useAuthStore';
import { useThemeStore } from '../../store/useThemeStore';
import { Input } from '../../components/ui/Input';
import { Button } from '../../components/ui/Button';
import { Card } from '../../components/ui/Card';
import { ToastNotification } from '../../components/shared/ToastNotification';

export const SettingsPage: React.FC = () => {
  const { user, updateProfileState } = useAuthStore();
  const { theme, toggleTheme } = useThemeStore();

  const [fullName, setFullName] = useState(user?.full_name || 'Tony Stark');
  const [bio, setBio] = useState(user?.bio || 'Genius, billionaire, playboy, film connoisseur.');
  const [country, setCountry] = useState(user?.country || 'United States');
  const [notifications, setNotifications] = useState(true);
  const [toastMessage, setToastMessage] = useState<string | null>(null);

  const handleSave = (e: React.FormEvent) => {
    e.preventDefault();
    updateProfileState({ full_name: fullName, bio, country });
    setToastMessage('Account settings updated successfully!');
  };

  return (
    <div className="space-y-8 text-left max-w-4xl">
      {/* Header */}
      <div className="border-b border-slate-800 pb-6">
        <h1 className="text-3xl font-black font-heading text-slate-100 flex items-center gap-3">
          <Settings className="w-8 h-8 text-rose-500" />
          <span>Account & Preferences</span>
        </h1>
        <p className="text-xs text-slate-400 mt-1">Manage your CineVerse profile, display theme, and notification preferences</p>
      </div>

      <form onSubmit={handleSave} className="space-y-6">
        {/* Profile Settings */}
        <Card className="space-y-4 p-6">
          <h3 className="text-lg font-bold text-slate-100 font-heading flex items-center gap-2">
            <UserIcon className="w-5 h-5 text-rose-400" />
            <span>Profile Details</span>
          </h3>

          <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
            <Input
              label="Full Name"
              value={fullName}
              onChange={(e) => setFullName(e.target.value)}
              required
            />
            <Input
              label="Country / Region"
              value={country}
              onChange={(e) => setCountry(e.target.value)}
            />
          </div>

          <div>
            <label className="block text-xs font-semibold uppercase tracking-wider text-slate-300 mb-1.5">
              Bio
            </label>
            <textarea
              value={bio}
              onChange={(e) => setBio(e.target.value)}
              rows={3}
              className="w-full bg-slate-950 text-slate-100 border border-slate-800 rounded-xl p-3 text-sm focus:outline-none focus:border-rose-500"
            />
          </div>
        </Card>

        {/* Theme Settings */}
        <Card className="space-y-4 p-6">
          <h3 className="text-lg font-bold text-slate-100 font-heading flex items-center gap-2">
            {theme === 'dark' ? <Moon className="w-5 h-5 text-purple-400" /> : <Sun className="w-5 h-5 text-amber-400" />}
            <span>Theme Preference</span>
          </h3>

          <div className="flex items-center justify-between p-3 bg-slate-950 rounded-xl border border-slate-800">
            <div>
              <p className="text-sm font-bold text-slate-200">Current Theme: {theme === 'dark' ? 'Dark Mode (Midnight)' : 'Light Mode'}</p>
              <p className="text-xs text-slate-400">Toggles background styling and contrast across all pages</p>
            </div>
            <Button type="button" variant="outline" size="sm" onClick={toggleTheme}>
              Switch to {theme === 'dark' ? 'Light' : 'Dark'}
            </Button>
          </div>
        </Card>

        {/* Notification Settings */}
        <Card className="space-y-4 p-6">
          <h3 className="text-lg font-bold text-slate-100 font-heading flex items-center gap-2">
            <Bell className="w-5 h-5 text-cyan-400" />
            <span>Notifications</span>
          </h3>

          <div className="flex items-center justify-between p-3 bg-slate-950 rounded-xl border border-slate-800">
            <div>
              <p className="text-sm font-bold text-slate-200">Activity & Recommendation Alerts</p>
              <p className="text-xs text-slate-400">Receive alerts when friends review saved movies or post in communities</p>
            </div>
            <input
              type="checkbox"
              checked={notifications}
              onChange={(e) => setNotifications(e.target.checked)}
              className="w-5 h-5 accent-rose-500 rounded cursor-pointer"
            />
          </div>
        </Card>

        <div className="flex justify-end">
          <Button type="submit" variant="primary" size="lg" leftIcon={<Save className="w-5 h-5" />}>
            Save Preferences
          </Button>
        </div>
      </form>

      <ToastNotification
        isOpen={!!toastMessage}
        onClose={() => setToastMessage(null)}
        message={toastMessage || ''}
      />
    </div>
  );
};
