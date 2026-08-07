import React, { useEffect, useState } from 'react';
import { Users, Plus, TrendingUp, MessageSquare, Sparkles } from 'lucide-react';
import { useCommunityStore } from '../../store/useCommunityStore';
import { useAuthStore } from '../../store/useAuthStore';
import { CommunityCard } from '../../components/community/CommunityCard';
import { Button } from '../../components/ui/Button';
import { Modal } from '../../components/ui/Modal';
import { Input } from '../../components/ui/Input';

export const CommunitiesPage: React.FC = () => {
  const { communities, fetchCommunities, createCommunity } = useCommunityStore();
  const { isAuthenticated } = useAuthStore();

  const [isModalOpen, setIsModalOpen] = useState(false);
  const [name, setName] = useState('');
  const [description, setDescription] = useState('');
  const [category, setCategory] = useState('Director Fanatics');

  useEffect(() => {
    fetchCommunities();
  }, [fetchCommunities]);

  const handleCreate = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!name.trim() || !description.trim()) return;
    await createCommunity({ name, description, category });
    setName('');
    setDescription('');
    setIsModalOpen(false);
  };

  return (
    <div className="space-y-8 text-left">
      {/* Header */}
      <div className="flex flex-col md:flex-row items-start md:items-center justify-between gap-4 border-b border-slate-800 pb-6">
        <div>
          <h1 className="text-3xl font-black font-heading text-slate-100 flex items-center gap-3">
            <Users className="w-8 h-8 text-purple-400" />
            <span>Cinephile Communities</span>
          </h1>
          <p className="text-xs text-slate-400 mt-1">Connect with enthusiasts, discuss directors, and explore film theories</p>
        </div>

        {isAuthenticated && (
          <Button variant="primary" leftIcon={<Plus className="w-4 h-4" />} onClick={() => setIsModalOpen(true)}>
            Create Community Group
          </Button>
        )}
      </div>

      {/* Grid */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
        {communities.map((c) => (
          <CommunityCard key={c.id} community={c} />
        ))}
      </div>

      {/* Create Community Modal */}
      <Modal isOpen={isModalOpen} onClose={() => setIsModalOpen(false)} title="Create New Community Hub">
        <form onSubmit={handleCreate} className="space-y-4 text-left">
          <Input
            label="Community Name"
            value={name}
            onChange={(e) => setName(e.target.value)}
            placeholder="e.g. Cyberpunk Film Guild"
            required
          />

          <div>
            <label className="block text-xs font-semibold uppercase tracking-wider text-slate-300 mb-1.5">
              Category
            </label>
            <select
              value={category}
              onChange={(e) => setCategory(e.target.value)}
              className="w-full bg-slate-950 text-slate-100 border border-slate-800 rounded-xl p-2.5 text-sm focus:outline-none focus:border-rose-500 font-medium"
            >
              <option value="Director Fanatics">Director Fanatics</option>
              <option value="Genre Lovers">Genre Lovers</option>
              <option value="Technical Cinema">Technical Cinema</option>
              <option value="Indie Film Club">Indie Film Club</option>
              <option value="General Discussion">General Discussion</option>
            </select>
          </div>

          <div>
            <label className="block text-xs font-semibold uppercase tracking-wider text-slate-300 mb-1.5">
              Description
            </label>
            <textarea
              value={description}
              onChange={(e) => setDescription(e.target.value)}
              placeholder="What topics, directors, or film styles will this group cover?"
              rows={3}
              required
              className="w-full bg-slate-950 text-slate-100 border border-slate-800 rounded-xl p-3 text-sm placeholder:text-slate-500 focus:outline-none focus:border-rose-500"
            />
          </div>

          <div className="flex justify-end gap-3 pt-2">
            <Button type="button" variant="ghost" onClick={() => setIsModalOpen(false)}>
              Cancel
            </Button>
            <Button type="submit" variant="primary">
              Launch Community
            </Button>
          </div>
        </form>
      </Modal>
    </div>
  );
};
