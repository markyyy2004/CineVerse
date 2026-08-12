# CineVerse Data Directory & Pipeline Overview

This directory contains the datasets, schema definitions, and feature stores utilized by the CineVerse recommendation engine and database services.

---

## 📁 Directory Structure

```text
data/
├── raw/                  # Ingested raw JSON entity files
│   ├── movies.json       # Movie catalog metadata (titles, overview, year, runtime)
│   ├── ratings.json      # User rating logs (user_id, movie_id, score, timestamp)
│   ├── reviews.json      # Written user reviews (user_id, movie_id, text)
│   ├── users.json        # User profile records (username, age, bio)
│   ├── watchlists.json   # User saved watchlist items
│   ├── actors.json       # Lead cast roster metadata
│   ├── directors.json    # Director metadata
│   ├── genres.json       # Genre taxonomies
│   ├── communities.json  # Cinephile discussion hubs
│   └── friendships.json  # User social graph relationships
├── cleaned/              # Sanitized, deduplicated, and validated JSON outputs
├── feature_store/        # Extracted TF-IDF metadata vectors and sparse interaction matrices
│   ├── movies_features.json
│   └── users_features.json
└── cineverse.db          # Production SQLite relational database instance
```

---

## 🔒 Dataset Transparency & Disclosure

The dataset utilized during development and demonstration consists of a combined dataset incorporating public movie metadata and synthetic user interaction logs (ratings, reviews, watchlists) generated for model benchmarking and system performance testing.

All analytical metrics presented in application charts reflect actual database entity counts, ensuring zero fabricated user numbers or inflated operational claims.

---

## 🔄 Data Cleaning & Preprocessing Pipeline

Raw files in `data/raw/` are ingested and processed through the sequence:
1. **Pydantic Validation**: Schema validation ensuring field types, numeric bounds, and key constraints.
2. **Deduplication**: Title-year deduplication preventing duplicate movie catalog records.
3. **Text Normalization**: Sanitation of title, overview, and cast strings.
4. **Relational Ingestion**: Seeding SQLite database (`cineverse.db`) using SQLAlchemy migration routines (`src/database/seed_database.py`).
