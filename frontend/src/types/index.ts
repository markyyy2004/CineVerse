// Complete CineVerse Data & API Types

export interface Movie {
  id: string;
  title: string;
  release_year: number;
  genre: string;
  rating: number;
  duration_minutes: number;
  poster_url?: string;
  backdrop_url?: string;
  description?: string;
  synopsis?: string;
  overview?: string;
  director?: string;

  director_id?: string;
  actors?: string[];
  cast?: { id: string; name: string; role: string; profile_path?: string }[];
  streaming_platforms?: string[];
  review_count?: number;
  vote_count?: number;
  likes_count?: number;
  tmdb_id?: string;
  original_title?: string;
  poster_path?: string;
  backdrop_path?: string;
  popularity?: number;
  original_language?: string;
  tagline?: string;
  youtube_video_id?: string;
  youtube_trailer_url?: string;
  trailer_url?: string;
  imdb_rating?: number;
  imdb_vote_count?: number;
  imdb_url?: string;
  cineverse_rating?: number;
  cineverse_vote_count?: number;
  featured?: boolean;
  trending?: boolean;
  is_active?: boolean;
}

export interface User {
  id: string;
  username: string;
  full_name: string;
  email?: string;
  role?: 'USER' | 'ADMIN' | string;
  is_active?: boolean;
  age?: number;
  bio?: string;
  country?: string;
  avatar_url?: string;
  movies_watched_count?: number;
  favorite_genres?: string[];
  favorite_actors?: string[];
  friends_count?: number;
  communities_count?: number;
  activity_score?: number;
  created_at?: string;
}


export interface Community {
  id: string;
  name: string;
  description: string;
  category?: string;
  member_count: number;
  banner_url?: string;
  avatar_url?: string;
  created_by?: string;
  posts_count?: number;
  trending_topic?: string;
  is_member?: boolean;
}

export interface CommunityPost {
  id: string;
  community_id: string;
  author_id: string;
  author_name: string;
  author_avatar?: string;
  title: string;
  content: string;
  likes_count: number;
  comments_count: number;
  created_at: string;
}

export interface Review {
  id: string;
  user_id: string;
  user_name?: string;
  user_avatar?: string;
  movie_id: string;
  movie_title?: string;
  movie_poster?: string;
  review_text: string;
  rating?: number;
  likes_count: number;
  timestamp: string;
}

export interface Rating {
  id: string;
  user_id: string;
  movie_id: string;
  score: number;
  timestamp: string;
}

export interface WatchlistItem {
  id: string;
  user_id: string;
  movie_id: string;
  added_date: string;
  movie?: Movie;
}

export interface Actor {
  id: string;
  name: string;
  birth_year?: number;
  nationality?: string;
  bio?: string;
  photo_url?: string;
  known_for?: string[];
  movies_count?: number;
}

export interface Director {
  id: string;
  name: string;
  birth_year?: number;
  nationality?: string;
  bio?: string;
  photo_url?: string;
  known_for?: string[];
  movies_count?: number;
}

export interface MovieRecommendation {
  movie_id: string;
  movie: Movie;
  score: number;
  reason: string;
}

export interface FriendRecommendation {
  user_id: string;
  user: User;
  mutual_friends: number;
  reason: string;
}

export interface CommunityRecommendation {
  community_id: string;
  community: Community;
  reason: string;
}

export interface UniversalSearchResults {
  movies: Movie[];
  users: User[];
  actors: Actor[];
  directors: Director[];
  communities: Community[];
}

export interface AnalyticsSummary {
  total_users: number;
  total_movies: number;
  total_reviews: number;
  total_communities: number;
  average_rating: number;
  top_genre: string;
  active_users_percentage: number;
  genre_distribution: { genre: string; count: number }[];
  ratings_distribution: { rating: number; count: number }[];
  monthly_activity: { month: string; views: number; reviews: number }[];
}

export interface ApiResponse<T> {
  status?: string;
  success?: boolean;
  data: T;
  message: string;
  page?: number;
  limit?: number;
  total_items?: number;
}

export interface AuthTokens {
  access_token: string;
  refresh_token: string;
  token_type: string;
}

export interface UserLoginPayload {
  username: string;
  password?: string;
}

export interface UserRegisterPayload {
  username: string;
  full_name: string;
  email?: string;
  password?: string;
  age?: number;
  bio?: string;
}
