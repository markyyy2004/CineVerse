"""Script to update README.md with Phase 12 FastAPI REST API documentation."""

from pathlib import Path

readme_path = Path("README.md")
with open(readme_path, "r", encoding="utf-8", errors="ignore") as f:
    content = f.read()

phase12_doc = """

---

## ⚡ Phase 12: FastAPI Backend & REST API

CineVerse Phase 12 transforms the platform into an enterprise-grade **RESTful Backend Service** using **FastAPI**, **Uvicorn**, **Pydantic**, **PyJWT**, and **OAuth2**, serving any web (React, Next.js), mobile (Flutter, iOS, Android), or desktop client.

---

### 🏗️ REST API Architecture

```text
 ┌──────────────────────────────────────────────────────────┐
 │            Client Frontend Applications                  │
 │          (React Web / Flutter Mobile / iOS)             │
 └────────────────────────────┬─────────────────────────────┘
                              │ HTTP Requests
                              ▼
 ┌──────────────────────────────────────────────────────────┐
 │                  FastAPI REST Router                     │
 │      Logging & Timing Middleware │ CORS Middleware       │
 └────────────────────────────┬─────────────────────────────┘
                              │
                              ▼
 ┌──────────────────────────────────────────────────────────┐
 │                   Dependency Injection                   │
 │       OAuth2 Security │ JWT Auth │ Role Authorization    │
 └────────────────────────────┬─────────────────────────────┘
                              │
                              ▼
 ┌──────────────────────────────────────────────────────────┐
 │                     Service Layer                        │
 │  AuthService │ RecommendationService │ SearchService...  │
 └────────────────────────────┬─────────────────────────────┘
                              │
                              ▼
 ┌──────────────────────────────────────────────────────────┐
 │                    Repository Layer                      │
 └────────────────────────────┬─────────────────────────────┘
                              │
                              ▼
 ┌──────────────────────────────────────────────────────────┐
 │                    Database Persistence                  │
 └──────────────────────────────────────────────────────────┘
```

---

### 🌐 API Endpoint Summary

| Router | Base Prefix | Endpoint Examples | Summary / Description |
| :--- | :--- | :--- | :--- |
| **Health Check** | `/api/v1/health` | `GET /health` | Application status & DB health |
| **Auth** | `/api/v1/auth` | `POST /register`, `POST /login`, `GET /me` | User registration & JWT authentication |
| **Users** | `/api/v1/users` | `GET /users`, `GET /users/{id}`, `PUT /users/{id}` | User account CRUD & profile management |
| **Movies** | `/api/v1/movies` | `GET /movies`, `GET /movies/trending`, `GET /movies/popular` | Catalog listing, filtering, sorting |
| **Search** | `/api/v1/search` | `GET /search?query=Inception` | Multi-entity universal search |
| **Recommendations**| `/api/v1/recommendations` | `GET /recommendations/movies/{id}` | Personalized movie & friend recommendations |
| **Communities** | `/api/v1/communities` | `GET /communities`, `POST /communities/{id}/join` | Enthusiast groups & membership |
| **Analytics & BI** | `/api/v1/analytics` | `GET /analytics/dashboard` | Executive BI dashboard overview metrics |
| **Ratings** | `/api/v1/ratings` | `POST /ratings`, `DELETE /ratings/{id}` | User movie star rating logs |
| **Reviews** | `/api/v1/reviews` | `POST /reviews`, `GET /reviews/movie/{id}` | Written movie reviews |
| **Watchlist** | `/api/v1/watchlist` | `POST /watchlist/add`, `GET /watchlist/{id}` | User watchlist queue management |

---

### 📦 Standardized API Response Format

Every API endpoint wraps response payloads into a predictable, type-safe JSON envelope:

```json
{
  "success": true,
  "message": "Movies retrieved successfully",
  "data": [...],
  "pagination": {
    "page": 1,
    "limit": 20,
    "total_items": 500,
    "total_pages": 25
  },
  "error": null,
  "timestamp": "2026-08-07T23:03:55Z"
}
```

---

### 🔐 Interactive API Documentation & Server Execution

#### 1. Interactive Swagger & ReDoc Documentation
- **Swagger UI**: [http://localhost:8000/docs](http://localhost:8000/docs)
- **ReDoc UI**: [http://localhost:8000/redoc](http://localhost:8000/redoc)

#### 2. Run Uvicorn Development Server
```bash
uvicorn src.api.app:app --reload --host 0.0.0.0 --port 8000
```
"""

if "## ⚡ Phase 12" not in content:
    content += phase12_doc
    with open(readme_path, "w", encoding="utf-8") as f:
        f.write(content)
    print("Successfully updated README.md with Phase 12 documentation!")
else:
    print("Phase 12 documentation already present in README.md.")
