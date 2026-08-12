# CineVerse — Production REST API Documentation

Base Endpoint: `http://localhost:8000/api/v1`

---

## 🔑 Authentication Endpoints
- `POST /auth/register`: Register new user account.
- `POST /auth/login`: Authenticate credentials & receive JWT token pair.
- `POST /auth/refresh`: Refresh expired JWT access token.

---

## 🎬 Movie & Recommendation Endpoints
- `GET /movies`: List paginated movies with genre/year filters.
- `GET /movies/trending`: Get real-time cached trending movies.
- `GET /movies/popular`: Get popular movies catalog.
- `GET /movies/{movie_id}`: Retrieve movie details.
- `GET /recommendations/{user_id}`: Production ML recommendations for target user ID.
- `GET /recommendations/social/{user_id}`: Multi-entity social recommendations (`movies`, `people`, `communities`).

---

## 💬 Review Intelligence & Sentiment Endpoints
- `POST /reviews`: Publish movie review.
- `GET /reviews/movie/{movie_id}`: List reviews for a movie.
- `GET /reviews/insights/{movie_id}`: Get NLP review intelligence, sentiment breakdown, and aspect insights (`acting`, `soundtrack`, `visuals`, `story`).

---

## 🛡️ Moderation & Health Endpoints
- `GET /health` (root & `/api/v1/health`): Check system status, DB connection, Redis status, ML model status.
- `POST /moderation/report`: Report inappropriate content or users.
- `POST /moderation/block`: Block a user.
- `POST /moderation/mute`: Mute a user.
- `GET /moderation/reports`: List pending content reports (Moderator/Admin role required).
- `POST /moderation/action`: Execute moderation action (`dismiss`, `warning`, `delete`, `suspend`, `ban`).
