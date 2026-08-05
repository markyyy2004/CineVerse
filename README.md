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

---

## 📁 Repository Directory Structure

```text
CineVerse/
├── config/                  # Configuration settings & environment variables
│   ├── __init__.py
│   └── settings.py
├── data/                    # Datasets storage
│   ├── cleaned/             # Preprocessed & sanitized JSON files
│   ├── generated/           # Synthetic datasets created via generation scripts
│   └── raw/                 # Ingested raw datasets
├── docs/                    # Project architecture & technical documentation
│   ├── Algorithms.md
│   ├── Architecture.md
│   ├── Dataset.md
│   └── Roadmap.md
├── logs/                    # Application runtime & audit logs
├── screenshots/             # Interface & analytics preview screenshots
├── src/                     # Core application source code
│   ├── __init__.py
│   ├── analytics/           # Analytics, trend reporting, and metrics engine
│   │   ├── __init__.py
│      └── engine.py
│   ├── cli/                 # User CLI application interface
│   │   ├── __init__.py
│      └── main.py
│   ├── data_cleaning/       # Preprocessing, normalization, validation routines
│   │   ├── __init__.py
│      └── cleaner.py
│   ├── data_loader/         # JSON ingestion, caching, and persistence layer
│   │   ├── __init__.py
│      └── loader.py
│   ├── models/              # Strongly typed entity models (Dataclasses / Pydantic)
│   │   ├── __init__.py
│      ├── actor.py
│      ├── community.py
│      ├── director.py
│      ├── movie.py
│      ├── rating.py
│      ├── review.py
│      ├── user.py
│      └── watchlist.py
│   ├── recommendation/      # Collaborative & content recommendation engine
│   │   ├── __init__.py
│      └── engine.py
│   ├── search/              # Search & indexing engine
│   │   ├── __init__.py
│      └── engine.py
│   └── utilities/           # Shared logging, formatters, and utility functions
│       ├── __init__.py
│       ├── helpers.py
│       └── logger.py
├── tests/                   # Automated unit & integration tests
│   ├── __init__.py
│   ├── test_analytics.py
│   ├── test_data_cleaning.py
│   ├── test_data_loader.py
│   ├── test_models.py
│   ├── test_recommendation.py
│   └── test_search.py
├── .gitignore
├── LICENSE
├── README.md
└── requirements.txt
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

4. **Verify Installation & Run Tests**:
   ```bash
   pytest
   ```

---

## 🗺️ Development Roadmap

- [x] **Phase 1: Project Foundation & Architecture**
  - Modular project directory structure setup
  - Configuration, models, and interface stubs creation
  - Architecture, dataset schema, and algorithm documentation
  - Version control initialization (`git`)
- [ ] **Phase 2: Massive Synthetic Dataset Generator**
  - Data generator script creation for 16 interconnected entity types
  - Realistic distribution generation (ratings, friendships, watchlists, genres)
- [ ] **Phase 3: Data Loader & Data Cleaning Modules**
  - Ingestion routines with error handling & caching
  - Cleaning pipelines (deduplication, normalization, missing data handling)
- [ ] **Phase 4: Search Engine & Analytics**
  - Full-text search and filtering across Movies, Actors, Users, and Communities
  - Statistical & trend analytics engine implementation
- [ ] **Phase 5: Recommendation Engines**
  - *People You May Know* (Graph-based mutual friends algorithm)
  - *Movies You Might Like* (Hybrid collaborative + content filtering)
  - *Communities You Might Like* (Interest & activity clustering)
- [ ] **Phase 6: Interactive Command Line Interface (CLI)**
  - Dynamic shell interface using `rich` for movie search, social feeds, and recommendation browsing
- [ ] **Phase 7: Full Test Coverage & Production Hardening**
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
