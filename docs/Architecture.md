# CineVerse Architecture Specification

## Overview

CineVerse is architected as a modular, layered Python platform designed for high performance, maintainability, and clean separation of concerns. Although Phase 1 utilizes JSON file persistence, the layered design ensures seamless future migration to relational databases (e.g., PostgreSQL) or graph databases (e.g., Neo4j).

---

## Architectural Layers

```text
+-------------------------------------------------------------------+
|                     Presentation Layer (src/cli)                  |
|                 Command Line Interface & User Views               |
+-------------------------------------------------------------------+
                                  |
                                  v
+-------------------------------------------------------------------+
|                     Service & Domain Layer                        |
|  +---------------------+ +------------------+ +-----------------+ |
|  | recommendation/     | | analytics/       | | search/         | |
|  +---------------------+ +------------------+ +-----------------+ |
+-------------------------------------------------------------------+
                                  |
                                  v
+-------------------------------------------------------------------+
|                        Data Access Layer                          |
|  +---------------------+ +------------------+ +-----------------+ |
|  | models/             | | data_loader/     | | data_cleaning/  | |
|  +---------------------+ +------------------+ +-----------------+ |
+-------------------------------------------------------------------+
                                  |
                                  v
+-------------------------------------------------------------------+
|                       Storage Layer (data/)                       |
|          data/raw/    data/cleaned/    data/generated/            |
+-------------------------------------------------------------------+
```

---

## Component Breakdown

### 1. Presentation Layer (`src/cli/`)
* **`main.py`**: Handles user input, menu rendering, terminal commands, and formats output tables using `rich` / `tabulate`.
* Interacts exclusively with the Service Layer; does not access raw JSON data directly.

### 2. Service & Domain Layer
* **`src/recommendation/engine.py`**: Encapsulates recommendation algorithms:
  * User-to-User collaborative filtering.
  * Content-based movie filtering (genres, actors, directors).
  * Community relevance scoring.
  * Friend suggestions via graph connectivity.
* **`src/analytics/engine.py`**: Computes aggregation metrics, trending scores, user engagement levels, and popular entity rankings.
* **`src/search/engine.py`**: Provides full-text indexing, multi-attribute filter matching, and fuzzy search functionality.

### 3. Data Access Layer
* **`src/models/`**: Strongly-typed domain entity classes (`User`, `Movie`, `Actor`, `Director`, `Community`, `Review`, `Rating`, `Watchlist`).
* **`src/data_loader/loader.py`**: Handles JSON file reading, validation against models, and standard in-memory indexing.
* **`src/data_cleaning/cleaner.py`**: Performs data validation, deduplication, missing-field interpolation, and sanitization before data is passed to services.

### 4. Storage & Utility Layer
* **`config/settings.py`**: System paths, configurable constants, default thresholds, and logger formats.
* **`src/utilities/`**: Centralized logging setup (`logger.py`) and common string/date/formatting utilities (`helpers.py`).

---

## Data Flow Pipeline

1. **Ingestion**: Raw or synthetic JSON files residing in `data/raw/` or `data/generated/` are read by `data_loader/loader.py`.
2. **Sanitization**: `data_cleaning/cleaner.py` validates schema compliance and cleans data, outputting cleaned datasets into `data/cleaned/`.
3. **Model Instantiation**: Data loader converts clean dicts into strongly typed Pydantic/Dataclass model instances in `src/models/`.
4. **Service Execution**: Services (`SearchEngine`, `RecommendationEngine`, `AnalyticsEngine`) receive initialized entity collections and execute domain logic.
5. **Display**: CLI views format output for user consumption.
