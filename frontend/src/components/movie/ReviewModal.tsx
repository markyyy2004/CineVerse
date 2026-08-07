import React, { useState } from 'react';
import { Modal } from '../ui/Modal';
import { Button } from '../ui/Button';
import { Star, MessageSquare } from 'lucide-react';
import { Movie } from '../../types';

export interface ReviewModalProps {
  isOpen: boolean;
  onClose: () => void;
  movie: Movie | null;
  onSubmit: (reviewText: string, rating: number) => Promise<void>;
}

export const ReviewModal: React.FC<ReviewModalProps> = ({ isOpen, onClose, movie, onSubmit }) => {
  const [reviewText, setReviewText] = useState('');
  const [rating, setRating] = useState(5);
  const [isSubmitting, setIsSubmitting] = useState(false);

  if (!movie) return null;

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!reviewText.trim()) return;
    setIsSubmitting(true);
    await onSubmit(reviewText, rating);
    setIsSubmitting(false);
    setReviewText('');
    onClose();
  };

  return (
    <Modal isOpen={isOpen} onClose={onClose} title={`Write Review for ${movie.title}`}>
      <form onSubmit={handleSubmit} className="space-y-5 text-left">
        <div className="flex items-center gap-3 p-3 bg-slate-950 rounded-xl border border-slate-800">
          <img src={movie.poster_url} alt={movie.title} className="w-12 h-16 object-cover rounded-lg" />
          <div>
            <h4 className="font-bold text-slate-100">{movie.title}</h4>
            <p className="text-xs text-slate-400">{movie.release_year} • {movie.genre}</p>
          </div>
        </div>

        <div>
          <label className="block text-xs font-semibold uppercase tracking-wider text-slate-300 mb-2">
            Your Rating: {rating} / 5 Stars
          </label>
          <div className="flex items-center gap-2">
            {[1, 2, 3, 4, 5].map((star) => (
              <button
                type="button"
                key={star}
                onClick={() => setRating(star)}
                className="p-1 text-slate-600 hover:scale-110 transition-transform"
              >
                <Star
                  className={`w-7 h-7 ${
                    star <= rating ? 'fill-amber-400 text-amber-400' : 'text-slate-700'
                  }`}
                />
              </button>
            ))}
          </div>
        </div>

        <div>
          <label className="block text-xs font-semibold uppercase tracking-wider text-slate-300 mb-1.5">
            Your Review
          </label>
          <textarea
            value={reviewText}
            onChange={(e) => setReviewText(e.target.value)}
            placeholder="Share your thoughts on cinematography, storyline, directing..."
            rows={4}
            required
            className="w-full bg-slate-950 text-slate-100 border border-slate-800 rounded-xl p-3 text-sm placeholder:text-slate-500 focus:outline-none focus:border-rose-500 focus:ring-1 focus:ring-rose-500"
          />
        </div>

        <div className="flex justify-end gap-3 pt-2">
          <Button type="button" variant="ghost" onClick={onClose}>
            Cancel
          </Button>
          <Button
            type="submit"
            variant="primary"
            isLoading={isSubmitting}
            leftIcon={<MessageSquare className="w-4 h-4" />}
          >
            Publish Review
          </Button>
        </div>
      </form>
    </Modal>
  );
};
