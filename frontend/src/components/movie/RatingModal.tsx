import React, { useState } from 'react';
import { Modal } from '../ui/Modal';
import { Button } from '../ui/Button';
import { Star } from 'lucide-react';
import { Movie } from '../../types';

export interface RatingModalProps {
  isOpen: boolean;
  onClose: () => void;
  movie: Movie | null;
  onSubmit: (score: number) => Promise<void>;
}

export const RatingModal: React.FC<RatingModalProps> = ({ isOpen, onClose, movie, onSubmit }) => {
  const [score, setScore] = useState(4.5);
  const [hoverScore, setHoverScore] = useState<number | null>(null);
  const [isSubmitting, setIsSubmitting] = useState(false);

  if (!movie) return null;

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setIsSubmitting(true);
    await onSubmit(score);
    setIsSubmitting(false);
    onClose();
  };

  const currentVal = hoverScore !== null ? hoverScore : score;

  return (
    <Modal isOpen={isOpen} onClose={onClose} title={`Rate ${movie.title}`}>
      <form onSubmit={handleSubmit} className="space-y-6 text-center py-2">
        <div className="flex flex-col items-center">
          <img src={movie.poster_url} alt={movie.title} className="w-24 h-36 object-cover rounded-xl shadow-lg mb-3 border border-slate-800" />
          <h4 className="font-bold text-slate-100 text-lg">{movie.title}</h4>
          <span className="text-3xl font-black text-amber-400 font-heading mt-2">
            {currentVal.toFixed(1)} / 5.0
          </span>
        </div>

        <div className="flex items-center justify-center gap-2">
          {[1, 2, 3, 4, 5].map((star) => (
            <button
              type="button"
              key={star}
              onMouseEnter={() => setHoverScore(star)}
              onMouseLeave={() => setHoverScore(null)}
              onClick={() => setScore(star)}
              className="p-1 text-slate-600 hover:scale-125 transition-transform"
            >
              <Star
                className={`w-8 h-8 ${
                  star <= currentVal ? 'fill-amber-400 text-amber-400' : 'text-slate-800'
                }`}
              />
            </button>
          ))}
        </div>

        <div className="flex justify-end gap-3 pt-2">
          <Button type="button" variant="ghost" onClick={onClose}>
            Cancel
          </Button>
          <Button
            type="submit"
            variant="gold"
            isLoading={isSubmitting}
            leftIcon={<Star className="w-4 h-4 fill-slate-950" />}
          >
            Submit Rating
          </Button>
        </div>
      </form>
    </Modal>
  );
};
