import React from 'react';
import { X, Film } from 'lucide-react';
import { Movie } from '../../types';

interface TrailerModalProps {
  isOpen: boolean;
  onClose: () => void;
  movie: Movie;
}

export const TrailerModal: React.FC<TrailerModalProps> = ({ isOpen, onClose, movie }) => {
  if (!isOpen) return null;

  const youtubeId = movie.youtube_video_id;
  const embedUrl = youtubeId ? `https://www.youtube-nocookie.com/embed/${youtubeId}?autoplay=1&rel=0` : null;

  return (
    <div className="fixed inset-0 z-50 flex items-center justify-center p-4 bg-slate-950/80 backdrop-blur-md animate-fade-in">
      <div className="relative w-full max-w-4xl bg-slate-900 border border-slate-800 rounded-2xl overflow-hidden shadow-2xl flex flex-col">
        {/* Header */}
        <div className="flex items-center justify-between p-4 px-6 border-b border-slate-800 bg-slate-950/60">
          <div className="flex items-center gap-2 text-slate-100 font-bold font-heading">
            <Film className="w-5 h-5 text-rose-500" />
            <span>Official Trailer — {movie.title} ({movie.release_year})</span>
          </div>
          <button
            onClick={onClose}
            className="p-1.5 rounded-full bg-slate-800 text-slate-400 hover:text-white hover:bg-rose-600/80 transition-all"
            title="Close Trailer"
          >
            <X className="w-5 h-5" />
          </button>
        </div>

        {/* Video Player */}
        <div className="relative aspect-video w-full bg-black">
          {embedUrl ? (
            <iframe
              src={embedUrl}
              title={`${movie.title} Official Trailer`}
              className="w-full h-full border-0"
              allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share"
              allowFullScreen
            />
          ) : (
            <div className="absolute inset-0 flex flex-col items-center justify-center text-slate-400 gap-3 p-6 text-center">
              <Film className="w-12 h-12 text-slate-600" />
              <p className="font-semibold text-lg text-slate-300">Trailer Unavailable</p>
              <p className="text-xs text-slate-500 max-w-md">
                No official trailer key is currently linked to this movie entry. Check back soon for updates.
              </p>
            </div>
          )}
        </div>

        {/* Footer info */}
        {movie.tagline && (
          <div className="p-3 px-6 bg-slate-950/40 text-center text-xs italic text-rose-400/90 font-medium">
            "{movie.tagline}"
          </div>
        )}
      </div>
    </div>
  );
};
