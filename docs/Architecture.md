# CineVerse — Technical Architecture Specification

## 🏗️ System Component Architecture

```text
                               ┌───────────────────────────┐
                               │  React 19 / Vite Frontend │
                               │        (Port 80)          │
                               └─────────────┬─────────────┘
                                             │ HTTP / REST
                                             ▼
                               ┌───────────────────────────┐
                               │  FastAPI Backend Service  │
                               │        (Port 8000)        │
                               └─────────────┬─────────────┘
                                             │
      ┌──────────────────────────────────────┼──────────────────────────────────────┐
      │                                      │                                      │
      ▼                                      ▼                                      ▼
┌───────────┐                          ┌───────────┐                          ┌───────────┐
│ Database  │                          │  Redis    │                          │ Hybrid ML │
│  Layer    │                          │  Cache    │                          │ & MLOps   │
│(Postgres/ │                          │ (Port     │                          │ System    │
│ SQLite)   │                          │  6379)    │                          │           │
└───────────┘                          └───────────┘                          └───────────┘
```

---

## 🗄️ Relational Data Model (Schema V2)

```text
+------------------+         +------------------+         +------------------+
|      users       |         |      movies      |         |   communities    |
+------------------+         +------------------+         +------------------+
| id (PK)          |         | id (PK)          |         | id (PK)          |
| username         |         | title            |         | name             |
| email            |         | release_year     |         | category         |
| role             |         | average_rating   |         | member_count     |
+--------┬---------+         | vote_count       |         +--------┬---------+
         │                   +--------┬---------+                  │
         │                            │                            │
         ▼                            ▼                            ▼
+----------------------------------------------------------------------------+
| ratings (id, user_id, movie_id, score, timestamp)                          |
| reviews (id, user_id, movie_id, review_text, likes_count, timestamp)       |
| friendships (user_id, friend_id, created_at)                               |
| watchlists (id, user_id, movie_id, added_date)                             |
| content_reports (id, reporter_id, entity_type, entity_id, status, action)  |
+----------------------------------------------------------------------------+
```

---

## ⚡ Data Flow & Query Optimization
1. **API Middleware:** `LoggingAndTimingMiddleware` captures timing, logs request metadata, injects security headers (`X-Frame-Options`, `X-Content-Type-Options`).
2. **Caching Strategy:** Requests for trending movies, popular titles, or movie details hit `RedisClient`. If cached, responses return in `<5ms`. On cache miss, database is queried and Redis key set with a 300s–600s TTL.
3. **Database Migration V2 Indexes:** Compound indexes on `movies(vote_count, average_rating)`, `ratings(user_id)`, `reviews(user_id)`, `reviews(timestamp)`, and `communities(category)` guarantee sub-millisecond query performance.
