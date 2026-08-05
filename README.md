# CineVerse

> **The Social Network for Movie Lovers**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python Version](https://img.shields.io/badge/python-3.12%2B-blue.svg)](https://www.python.org/)
[![Code Style: PEP 8](https://img.shields.io/badge/code%20style-PEP%208-green.svg)](https://www.python.org/dev/peps/pep-0008/)

---

## 🎬 Executive Summary

**CineVerse** is an industry-grade, social network and recommendation platform built for cinema enthusiasts, inspired by platforms like **Netflix**, **IMDb**, and **Letterboxd**.

CineVerse allows users to:
* **Connect with Friends**: Follow fellow movie lovers, discover shared film tastes, and view friend watch activities.
* **Explore Cinema Catalog**: Comprehensive catalog of movies, genres, actors, directors, studios, streaming platforms, and awards.
* **Join Movie Communities**: Engage with micro-communities centered around niche cinema, directors, or genres.
* **Ratings & Reviews**: Share rich reviews, star ratings, and custom movie watchlists.
* **Intelligent Recommendations**: High-performance algorithms providing recommendations for *People You May Know*, *Movies You Might Like*, and *Communities You Might Like*.
* **Advanced Analytics**: Real-time insights into trending movies, top directors, active users, and genre demographics.

---

## 🏗️ Software Architecture

```text
               +----------------------------------+
               |        JSON Data Store           |
               | (data/raw, cleaned, generated)   |
               +----------------------------------+
                                |
                                v
               +----------------------------------+
               |       Data Loader Module         |
               +----------------------------------+
                                |
                                v
               +----------------------------------+
               |      Data Cleaning Module        |
               +----------------------------------+
                                |
                                v
               +----------------------------------+
               |          Search Engine           |
               +----------------------------------+
                                |
        +-----------------------+-----------------------+
        |                       |                       |
        v                       v                       v
+---------------+       +---------------+       +---------------+
| Recommendation|       |   Analytics   |       | User Profiles |
|    Engine     |       |    Engine     |       |    & Models   |
+---------------+       +---------------+       +---------------+
        |                       |                       |
        +-----------------------+-----------------------+
                                |
                                v
               +----------------------------------+
               |     Command Line Interface       |
               +----------------------------------+
```

## 📁 Repository Directory Structure

```text
CineVerse/
├── config/                  # Configuration settings & dataset config
│   ├── __init__.py
│   ├── dataset_config.py    # Target dataset sizes & random seed configuration
│   └── settings.py          # Central path & runtime settings
├── data/                    # Datasets storage
│   ├── cleaned/             # Preprocessed & sanitized JSON files
│   ├── generated/           # Synthetic datasets created via generation scripts
│   └── raw/                 # Ingested raw datasets (users.json, movies.json, etc.)
├── docs/                    # Project architecture & technical documentation
│   ├── Algorithms.md
│   ├── Architecture.md
│   ├── Dataset.md
│   └── Roadmap.md
├── logs/                    # Application runtime & audit logs (application.log)
├── scripts/                 # Synthetic dataset generator scripts
│   ├── generate_actors.py
│   ├── generate_all.py      # Master orchestrator script
│   ├── generate_communities.py
│   ├── generate_directors.py
│   ├── generate_friendships.py
│   ├── generate_lookups.py   # Lookup datasets generator
│   ├── generate_movies.py
│   ├── generate_ratings.py
│   ├── generate_reviews.py
│   ├── generate_users.py
│   └── generate_watchlists.py
├── screenshots/             # Interface & analytics preview screenshots
├── src/                     # Core application source code
│   ├── __init__.py
│   ├── analytics/           # Analytics, trend reporting, and metrics engine
│   │   ├── __init__.py
│   │   └── engine.py
│   ├── cli/                 # User CLI application interface
│   │   ├── __init__.py
│   │   └── main.py
│   ├── data_cleaning/       # Preprocessing, normalization, validation routines
│   │   ├── __init__.py
│   │   └── cleaner.py
│   ├── data_loader/         # Reusable Data Access Layer (DAL)
│   │   ├── __init__.py
│   │   ├── cache.py         # In-memory cache manager
│   │   ├── exceptions.py    # Custom domain exceptions
│   │   ├── file_loader.py   # Low-level pathlib JSON I/O
│   │   ├── loader.py        # Main DataLoader DAL API interface
│   │   ├── logger.py        # Structured logging configuration
│   │   └── validators.py    # Entity validation engine
│   ├── models/              # Strongly typed entity models
│   │   ├── __init__.py
│   │   ├── actor.py
│   │   ├── community.py
│   │   ├── director.py
│   │   ├── movie.py
│   │   ├── rating.py
│   │   ├── review.py
│   │   ├── user.py
│   │   └── watchlist.py
│   ├── recommendation/      # Collaborative & content recommendation engine
│   │   ├── __init__.py
│   │   └── engine.py
│   ├── search/              # Search & indexing engine
│   │   ├── __init__.py
│   │   └── engine.py
│   └── utilities/           # Shared logging, formatters, and utility functions
│       ├── __init__.py
│       ├── helpers.py
│       └── logger.py
├── tests/                   # Automated unit & integration tests
│   ├── __init__.py
│   ├── test_analytics.py
│   ├── test_data_cleaning.py
│   ├── test_data_loader.py
│   ├── test_dataset_generator.py
│   ├── test_loader.py
│   ├── test_models.py
│   ├── test_recommendation.py
│   ├── test_search.py
│   └── test_validator.py
├── .gitignore
├── LICENSE
├── README.md
└── requirements.txt
```

---

## ⚡ Data Loading & Validation Engine (Phase 3)

CineVerse features a enterprise-grade Data Access Layer (DAL) located in `src/data_loader/`. Rather than reading JSON files directly in application code, all higher-level modules query data via `DataLoader` with automatic validation, error logging, and in-memory caching.

### Architecture Data Flow

```text
Application Modules (Search, Analytics, Recommendations)
          │
          ▼
   src/data_loader/loader.py (DataLoader API)
          │
  ┌───────┴────────┐
  ▼                ▼
CacheManager    Validators (DatasetValidator)
(cache.py)         │
  │                ▼
  └───────► FileLoader (file_loader.py)
                   │
                   ▼
          JSON Files (data/raw/*.json)
```

### Key Components

* **`loader.py`**: High-level Data Access Layer providing methods such as `load_users()`, `load_movies()`, `load_all()`, `save_dataset()`, `clear_cache()`, and `reload_data()`.
* **`file_loader.py`**: Handles low-level file I/O operations using `pathlib.Path` with error handling for missing files and malformed JSON.
* **`validators.py`**: Validates entity records for missing required keys, duplicate primary keys, value bounds (age 13-100, ratings 1.0-5.0, runtime > 0), and foreign key reference integrity.
* **`cache.py`**: In-memory caching manager preventing redundant disk I/O. Subsequent calls return cached data unless `force_reload=True` or `clear_cache()` is called.
* **`exceptions.py`**: Custom exception hierarchy:
  * `DataLoaderError` (Base exception)
  * `DatasetNotFoundError` (Inherits `FileNotFoundError`)
  * `ValidationError`
  * `DuplicateIDError`
  * `InvalidReferenceError`
  * `CorruptedFileError`
* **`logger.py`**: Structured logging configured to record events in `logs/application.log` and standard output.

---

## 🎬 Massive Synthetic Dataset Generator Engine

CineVerse includes a production-grade synthetic dataset generator engine capable of generating over 200,000 interconnected records across 15 JSON datasets using a fixed random seed for exact reproducibility.

### Target Dataset Sizes

| Dataset             | Records | Output File Path                  |
| ------------------- | ------- | --------------------------------- |
| **Users**           | 5,000   | `data/raw/users.json`              |
| **Movies**          | 10,000  | `data/raw/movies.json`             |
| **Actors**          | 2,000   | `data/raw/actors.json`             |
| **Directors**       | 800     | `data/raw/directors.json`          |
| **Genres**          | 30      | `data/raw/genres.json`             |
| **Communities**     | 500     | `data/raw/communities.json`        |
| **Reviews**         | 50,000  | `data/raw/reviews.json`            |
| **Ratings**         | 100,000 | `data/raw/ratings.json`            |
| **Friendships**     | 60,000  | `data/raw/friendships.json`        |
| **Watchlists**      | 20,000  | `data/raw/watchlists.json`         |
| **Countries**       | 80      | `data/raw/countries.json`          |
| **Languages**       | 25      | `data/raw/languages.json`          |
| **Studios**         | 300     | `data/raw/studios.json`            |
| **Streaming**       | 15      | `data/raw/streaming_platforms.json`|
| **Awards**          | 100     | `data/raw/awards.json`             |

### Entity Dependency Flow

Generator scripts execute in strict dependency order to guarantee zero broken foreign keys or missing references:

```text
Genres -> Countries -> Languages -> Studios -> Streaming Platforms -> Awards
  ↓
Actors -> Directors -> Movies -> Communities -> Users -> Friendships -> Ratings -> Reviews -> Watchlists
```

### Dataset Generation Instructions

To run the generator engine and populate all `data/raw/*.json` files:

```bash
python scripts/generate_all.py
```

### Configuration Parameters (`config/dataset_config.py`)

Dataset target sizes and the global random seed can be customized in `config/dataset_config.py`:

```python
RANDOM_SEED = 42

NUM_USERS = 5000
NUM_MOVIES = 10000
NUM_ACTORS = 2000
NUM_DIRECTORS = 800
NUM_COMMUNITIES = 500
NUM_REVIEWS = 50000
NUM_RATINGS = 100000
NUM_FRIENDSHIPS = 60000
NUM_WATCHLISTS = 20000
```

---

## 🛠️ Technology Stack

* **Language**: Python 3.12+
* **Data Format**: JSON (Pure Python file-based persistence)
* **Code Standards**: PEP 8 compliance, Type Hinting (`typing` module), Docstrings (Google format)
* **Data Models**: Pydantic / Python Data Classes
* **Testing Framework**: `pytest` & `pytest-cov`
* **Code Formatting & Linting**: `black`, `flake8`, `mypy`, `isort`

---

## 🚀 Getting Started

### Prerequisites

* Python 3.12 or higher installed on your machine.
* Git installed.

### Installation

1. **Clone the Repository**:
   ```bash
   git clone https://github.com/your-username/CineVerse.git
   cd CineVerse
   ```

2. **Create a Virtual Environment**:
   ```bash
   # Windows
   python -m venv venv
   venv\Scripts\activate

   # macOS / Linux
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Generate Datasets**:
   ```bash
   python scripts/generate_all.py
   ```

5. **Verify Installation & Run Tests**:
   ```bash
   python -m unittest discover tests
   ```

---

## 🗺️ Development Roadmap

- [x] **Phase 1: Project Foundation & Architecture**
  - Modular project directory structure setup
  - Configuration, models, and interface stubs creation
  - Architecture, dataset schema, and algorithm documentation
  - Version control initialization (`git`)
- [x] **Phase 2: Massive Synthetic Dataset Generator**
  - Data generator script creation for 15 interconnected entity types
  - Realistic distribution generation (ratings, friendships, watchlists, genres)
  - Master pipeline orchestrator `scripts/generate_all.py` with validation
- [x] **Phase 3: Data Loader & Validation Engine**
  - Reusable Data Access Layer (DAL) with `DataLoader` API
  - Comprehensive schema and business rule validation (`DatasetValidator`)
  - Performance optimization via in-memory dataset caching (`CacheManager`)
  - Custom domain exception handling & structured logging (`logs/application.log`)
- [ ] **Phase 4: Data Cleaning & Preprocessing Engine**
  - Cleaning pipelines (deduplication, normalization, missing data handling)
- [ ] **Phase 5: Search Engine & Analytics**
  - Full-text search and filtering across Movies, Actors, Users, and Communities
  - Statistical & trend analytics engine implementation
- [ ] **Phase 6: Recommendation Engines**
  - *People You May Know* (Graph-based mutual friends algorithm)
  - *Movies You Might Like* (Hybrid collaborative + content filtering)
  - *Communities You Might Like* (Interest & activity clustering)
- [ ] **Phase 7: Interactive Command Line Interface (CLI)**
  - Dynamic shell interface using `rich` for movie search, social feeds, and recommendation browsing
- [ ] **Phase 8: Full Test Coverage & Production Hardening**
  - Comprehensive unit & integration testing suite

---

## 🌿 Git Branching & Workflow Strategy

To maintain a clean version history, we use a topic-branch workflow:

* `main`: Production-ready releases only.
* `develop`: Integration branch for tested feature additions.
* `feature/data-loader`: Ingestion and persistence development.
* `feature/data-cleaning`: Data preprocessing workflows.
* `feature/recommendation`: Recommendation algorithm engines.
* `feature/search`: Indexing and query engine.
* `feature/analytics`: Analytics and reporting features.

### Commit Message Convention
```text
<type>: <short summary>

[optional detailed body]
```
Examples:
* `feat: initialize Phase 1 CineVerse project structure`
* `docs: add comprehensive dataset schema documentation`
* `test: add unit tests for user entity model`

---

## 📄 License

Distributed under the MIT License. See [`LICENSE`](LICENSE) for details.
