import React, { useEffect, useState } from 'react';
import { useParams, Link } from 'react-router-dom';
import { Star, Clock, Heart, Share2, MessageSquare, ThumbsUp, ArrowLeft, Tv, Play, LogIn } from 'lucide-react';
import { useMovieStore } from '../../store/useMovieStore';
import { useAuthStore } from '../../store/useAuthStore';
import { Button } from '../../components/ui/Button';
import { Badge } from '../../components/ui/Badge';
import { Card } from '../../components/ui/Card';
import { ReviewModal } from '../../components/movie/ReviewModal';
import { RatingModal } from '../../components/movie/RatingModal';
import { TrailerModal } from '../../components/movie/TrailerModal';
import { MovieCard } from '../../components/movie/MovieCard';
import { ToastNotification } from '../../components/shared/ToastNotification';

export const MovieDetailsPage: React.FC = () => {
  const { id } = useParams<{ id: string }>();
  const { selectedMovie, userRating, movies, reviews, isLoading, fetchMovieById, toggleWatchlist, watchlist, rateMovie, addReview } = useMovieStore();
  const { user, isAuthenticated } = useAuthStore();

  const [isReviewOpen, setIsReviewOpen] = useState(false);
  const [isRatingOpen, setIsRatingOpen] = useState(false);
  const [isTrailerOpen, setIsTrailerOpen] = useState(false);
  const [likesCount, setLikesCount] = useState(0);
  const [isLiked, setIsLiked] = useState(false);
  const [toastMessage, setToastMessage] = useState<string | null>(null);

  const movieId = id || 'm1';
  const isSaved = watchlist.some((w) => w.movie_id === movieId);

  useEffect(() => {
    fetchMovieById(movieId, user?.id);
  }, [movieId, user?.id, fetchMovieById]);

  useEffect(() => {
    if (selectedMovie) {
      setLikesCount(selectedMovie.likes_count || 0);
    }
  }, [selectedMovie]);

  if (isLoading || !selectedMovie) {
    return (
      <div className="py-20 text-center text-slate-400">
        <p className="text-lg font-bold">Loading Movie Details...</p>
      </div>
    );
  }

  const handleWatchlist = async () => {
    if (!isAuthenticated || !user) {
      setToastMessage('Sign in to add movies to your watchlist.');
      return;
    }
    await toggleWatchlist(user.id, selectedMovie.id);
    setToastMessage(isSaved ? 'Removed from Watchlist' : 'Added to Watchlist!');
  };

  const handleRateClick = () => {
    if (!isAuthenticated || !user) {
      setToastMessage('Sign in to rate this movie.');
      return;
    }
    setIsRatingOpen(true);
  };

  const handleReviewClick = () => {
    if (!isAuthenticated || !user) {
      setToastMessage('Sign in to write a review.');
      return;
    }
    setIsReviewOpen(true);
  };

  const handleLike = () => {
    if (isLiked) {
      setLikesCount((prev) => prev - 1);
      setIsLiked(false);
    } else {
      setLikesCount((prev) => prev + 1);
      setIsLiked(true);
      setToastMessage('Liked movie!');
    }
  };

  const handleShare = () => {
    navigator.clipboard?.writeText(window.location.href);
    setToastMessage('Movie link copied to clipboard!');
  };

  const handleRatingSubmit = async (score: number) => {
    if (!user) return;
    const success = await rateMovie(user.id, selectedMovie.id, score);
    if (success) {
      setToastMessage(`Your rating of ${score}★ has been saved!`);
    } else {
      setToastMessage('Unable to log rating. Please try again.');
    }
  };

  const handleReviewSubmit = async (reviewText: string, rating: number) => {
    if (!user) return;
    const success = await addReview({ user_id: user.id, movie_id: selectedMovie.id, review_text: reviewText, rating });
    if (success) {
      // Also log rating if user selected one
      if (rating) {
        await rateMovie(user.id, selectedMovie.id, rating);
      }
      setToastMessage('Review published successfully!');
    } else {
      setToastMessage('Unable to publish review. Please try again.');
    }
  };

  return (
    <div className="space-y-12 text-left">
      <Link to="/movies" className="inline-flex items-center gap-2 text-xs font-bold text-slate-400 hover:text-white">
        <ArrowLeft className="w-4 h-4" /> Back to Catalog
      </Link>

      {/* Hero Backdrop Section */}
      <section className="relative rounded-3xl overflow-hidden border border-slate-800 bg-slate-950 p-6 sm:p-10 flex flex-col md:flex-row items-center md:items-end gap-8 min-h-[420px]">
        <img
          src={selectedMovie.backdrop_url || selectedMovie.poster_url}
          alt={selectedMovie.title}
          className="absolute inset-0 w-full h-full object-cover opacity-30 mix-blend-luminosity"
        />
        <div className="absolute inset-0 bg-gradient-to-t from-slate-950 via-slate-950/80 to-transparent" />

        {/* Poster */}
        <div className="relative z-10 w-48 sm:w-56 shrink-0 aspect-[2/3] rounded-2xl overflow-hidden shadow-2xl border border-slate-700 ring-4 ring-slate-900">
          <img src={selectedMovie.poster_url} alt={selectedMovie.title} className="w-full h-full object-cover" />
        </div>

        {/* Info */}
        <div className="relative z-10 flex-1 space-y-4">
          <div className="flex items-center gap-2 flex-wrap">
            <Badge variant="rose">{selectedMovie.genre}</Badge>
            {selectedMovie.imdb_rating ? (
              <Badge variant="gold" className="gap-1 font-bold">
                <Star className="w-3.5 h-3.5 fill-amber-400" />
                <span>IMDb {selectedMovie.imdb_rating.toFixed(1)} / 10</span>
              </Badge>
            ) : null}
            <Badge variant="purple" className="gap-1 font-bold">
              <Star className="w-3.5 h-3.5 fill-purple-400" />
              <span>
                CineVerse:{' '}
                {selectedMovie.rating && selectedMovie.rating > 0
                  ? `${selectedMovie.rating.toFixed(1)} / 10${
                      selectedMovie.vote_count ? ` (${selectedMovie.vote_count.toLocaleString()} ratings)` : ''
                    }`
                  : 'No ratings yet'}
              </span>
            </Badge>
            {userRating && (
              <Badge variant="green" className="gap-1 font-bold">
                <Star className="w-3.5 h-3.5 fill-emerald-400" />
                <span>Your rating: {userRating.score} ★</span>
              </Badge>
            )}
            <span className="text-xs text-slate-400 flex items-center gap-1 font-semibold">
              <Clock className="w-3.5 h-3.5" /> {selectedMovie.duration_minutes} min
            </span>
          </div>

          <h1 className="text-3xl sm:text-4xl lg:text-5xl font-black font-heading text-slate-100">
            {selectedMovie.title} <span className="text-slate-400 text-2xl font-normal">({selectedMovie.release_year})</span>
          </h1>

          {selectedMovie.tagline && (
            <p className="text-xs italic font-medium text-rose-400">
              "{selectedMovie.tagline}"
            </p>
          )}

          <p className="text-sm text-slate-300 leading-relaxed max-w-3xl">
            {selectedMovie.description}
          </p>

          <div className="flex items-center gap-4 text-xs font-semibold text-slate-300">
            <span>Director: <Link to={`/directors/${selectedMovie.director_id || 'd1'}`} className="text-rose-400 hover:underline">{selectedMovie.director || 'Christopher Nolan'}</Link></span>
          </div>

          {/* Action Buttons: Watch Trailer, Watchlist, Rate, Review, Like, Share */}
          <div className="flex flex-wrap items-center gap-3 pt-4 border-t border-slate-800/80">
            <Button
              onClick={() => setIsTrailerOpen(true)}
              variant="primary"
              leftIcon={<Play className="w-4 h-4 fill-white" />}
              className="shadow-lg shadow-rose-600/30"
            >
              Watch Trailer
            </Button>

            <Button
              onClick={handleWatchlist}
              variant={isSaved ? 'secondary' : 'outline'}
              leftIcon={<Heart className={`w-4 h-4 ${isSaved ? 'fill-rose-400 text-rose-400' : ''}`} />}
            >
              {isSaved ? 'In Watchlist' : '+ Watchlist'}
            </Button>

            <Button
              onClick={handleRateClick}
              variant="gold"
              leftIcon={<Star className="w-4 h-4 fill-slate-950" />}
            >
              {userRating ? `Edit Rating (${userRating.score}★)` : 'Rate Movie'}
            </Button>

            <Button
              onClick={handleReviewClick}
              variant="outline"
              leftIcon={<MessageSquare className="w-4 h-4" />}
            >
              Write Review
            </Button>

            <Button
              onClick={handleLike}
              variant={isLiked ? 'secondary' : 'ghost'}
              leftIcon={<ThumbsUp className={`w-4 h-4 ${isLiked ? 'text-rose-400 fill-rose-400' : ''}`} />}
            >
              {likesCount} Likes
            </Button>

            <Button onClick={handleShare} variant="ghost" leftIcon={<Share2 className="w-4 h-4" />}>
              Share
            </Button>
          </div>
        </div>
      </section>

      {/* Cast & Streaming Row */}
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
        {/* Main Cast */}
        <section className="lg:col-span-2 space-y-4">
          <h3 className="text-xl font-bold font-heading text-slate-100">Featured Cast</h3>
          <div className="grid grid-cols-1 sm:grid-cols-3 gap-4">
            {(selectedMovie.actors || ['Matthew McConaughey', 'Anne Hathaway', 'Jessica Chastain']).map((actor, idx) => (
              <Card key={actor} className="flex items-center gap-3 p-3">
                <div className="w-10 h-10 rounded-full bg-rose-950/60 text-rose-400 font-bold flex items-center justify-center border border-rose-500/30">
                  {actor[0]}
                </div>
                <div>
                  <Link to={`/actors/a${idx + 1}`}>
                    <h4 className="font-bold text-slate-200 text-sm hover:text-rose-400 transition-colors">{actor}</h4>
                  </Link>
                  <p className="text-[11px] text-slate-500">Lead Role</p>
                </div>
              </Card>
            ))}
          </div>
        </section>

        {/* Streaming Platforms */}
        <section className="space-y-4">
          <h3 className="text-xl font-bold font-heading text-slate-100 flex items-center gap-2">
            <Tv className="w-5 h-5 text-cyan-400" />
            <span>Streaming Platforms</span>
          </h3>
          <Card className="p-4 space-y-2">
            {(selectedMovie.streaming_platforms || ['Netflix', 'Max', 'Prime Video']).map((platform) => (
              <div key={platform} className="flex items-center justify-between p-2 rounded-xl bg-slate-950 border border-slate-800 text-xs font-semibold">
                <span className="text-slate-200">{platform}</span>
                <span className="text-emerald-400 text-[11px]">Included with Sub</span>
              </div>
            ))}
          </Card>
        </section>
      </div>

      {/* User Reviews Section */}
      <section className="space-y-4">
        <div className="flex items-center justify-between">
          <h3 className="text-2xl font-bold font-heading text-slate-100">Reviews ({reviews.length})</h3>
          <Button size="sm" variant="primary" onClick={handleReviewClick}>
            + Write Review
          </Button>
        </div>

        {reviews.length > 0 ? (
          <div className="space-y-4">
            {reviews.map((rev) => (
              <Card key={rev.id} className="p-5 space-y-2">
                <div className="flex items-center justify-between">
                  <div className="flex items-center gap-3">
                    <img src={rev.user_avatar} alt={rev.user_name} className="w-9 h-9 rounded-full object-cover ring-2 ring-slate-800" />
                    <div>
                      <h4 className="font-bold text-slate-100 text-sm">{rev.user_name}</h4>
                      <p className="text-[11px] text-slate-500">{rev.timestamp}</p>
                    </div>
                  </div>
                  <Badge variant="gold" className="font-bold">
                    {rev.rating || 5.0} ★
                  </Badge>
                </div>
                <p className="text-sm text-slate-300 leading-relaxed font-sans pt-1">
                  "{rev.review_text}"
                </p>
              </Card>
            ))}
          </div>
        ) : (
          <div className="p-8 text-center bg-slate-900/40 border border-slate-800 rounded-2xl text-slate-400 text-sm">
            No reviews yet. Be the first to share your thoughts.
          </div>
        )}
      </section>

      {/* Related Movie Recommendations */}
      <section className="space-y-4">
        <h3 className="text-2xl font-bold font-heading text-slate-100">Similar Recommended Movies</h3>
        <div className="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 lg:grid-cols-4 gap-6">
          {movies.filter((m) => m.id !== selectedMovie.id).slice(0, 4).map((m) => (
            <MovieCard key={m.id} movie={m} />
          ))}
        </div>
      </section>

      {/* Modals & Toasts */}
      <ReviewModal
        isOpen={isReviewOpen}
        onClose={() => setIsReviewOpen(false)}
        movie={selectedMovie}
        onSubmit={handleReviewSubmit}
      />

      <RatingModal
        isOpen={isRatingOpen}
        onClose={() => setIsRatingOpen(false)}
        movie={selectedMovie}
        onSubmit={handleRatingSubmit}
      />

      <TrailerModal
        isOpen={isTrailerOpen}
        onClose={() => setIsTrailerOpen(false)}
        movie={selectedMovie}
      />

      <ToastNotification
        isOpen={!!toastMessage}
        onClose={() => setToastMessage(null)}
        message={toastMessage || ''}
      />
    </div>
  );
};

export default MovieDetailsPage;
