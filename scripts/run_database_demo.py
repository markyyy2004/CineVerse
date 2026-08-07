"""Demonstration runner script for Phase 11 Database Layer & Persistence."""

import time
from pathlib import Path
from src.database import (
    DatabaseConnection,
    DatabaseManager,
    MigrationManager,
    DatabaseSeeder,
    TransactionManager,
    QueryBuilder,
    UserRepository,
    MovieRepository,
    RatingRepository,
    SchemaValidator,
    BackupManager,
    RestoreManager,
)


def main():
    print("=" * 60)
    print("     CineVerse Database Layer & Persistence Initialization")
    print("=" * 60)

    # 1. Initialize Connection & Database Manager
    db_file = Path("data/cineverse.db")
    conn_mgr = DatabaseConnection(db_type="sqlite", db_path=db_file)
    db = DatabaseManager(conn_mgr)

    # 2. Migration
    print("\n[1] Running Schema Migrations...")
    mig_mgr = MigrationManager(db)
    ver = mig_mgr.run_migrations()
    print(f" -> Database schema at Version {ver}")

    # 3. Schema Validation
    validator = SchemaValidator(db)
    val_res = validator.validate_schema()
    print(f" -> Schema Validation: {'PASSED' if val_res['is_valid'] else 'FAILED'}")
    print(f" -> Existing Tables: {val_res['existing_tables_count']} / {val_res['expected_tables_count']}")

    # 4. Database Seeding
    print("\n[2] Seeding Database from JSON Datasets (First 500 items per table)...")
    seeder = DatabaseSeeder(data_dir=Path("data/cleaned"), db_manager=db)
    summary = seeder.seed_all(max_items=500)
    for table, count in summary.items():
        print(f" -> Seeded {table}: {count:,} records")

    # 5. Repository Pattern & CRUD Operations
    print("\n[3] Testing Repository Pattern CRUD Operations...")
    user_repo = UserRepository(db)
    movie_repo = MovieRepository(db)
    rating_repo = RatingRepository(db)

    print(f" -> Total Users in DB: {user_repo.count():,}")
    print(f" -> Total Movies in DB: {movie_repo.count():,}")

    top_movies = movie_repo.get_top_rated(limit=3)
    print(" -> Top 3 Rated Movies:")
    for m in top_movies:
        print(f"     * {m['title']} ({m['release_year']}) - Rating: {m['average_rating']}/5.0 ({m['vote_count']} votes)")

    # 6. Query Builder Demonstration & Performance Benchmark
    print("\n[4] Query Builder & Performance Benchmarks...")
    qb = QueryBuilder("sqlite")
    sql, params = (
        qb.select("id", "title", "release_year", "average_rating")
          .from_table("movies")
          .where("average_rating >= ?", 4.0)
          .order_by("average_rating", "DESC")
          .limit(5)
          .build()
    )
    t0 = time.time()
    res = db.fetch_all(sql, params)
    query_duration_ms = (time.time() - t0) * 1000.0
    print(f" -> Query Builder Execution Time: {query_duration_ms:.2f} ms (< 100 ms requirement)")

    # 7. Transaction Management Demonstration
    print("\n[5] Testing Atomic Transaction Management...")
    tx_mgr = TransactionManager(conn_mgr)
    t_tx0 = time.time()
    with tx_mgr.transaction() as conn:
        cursor = conn.cursor()
        cursor.execute("INSERT OR REPLACE INTO ratings (id, user_id, movie_id, score, timestamp) VALUES ('r_demo_1', '1', '1', 5.0, '2026-08-07');")
        cursor.execute("UPDATE users SET social_score = social_score + 10 WHERE id = '1';")
    tx_duration_ms = (time.time() - t_tx0) * 1000.0
    print(f" -> Transaction Insert Rating Execution Time: {tx_duration_ms:.2f} ms (< 50 ms requirement)")

    # 8. Backup System
    print("\n[6] Creating Database Backup...")
    backup_mgr = BackupManager(backup_dir=Path("backups"), db_manager=db)
    backup_file = backup_mgr.create_file_backup("database_backup.db")
    dump_file = backup_mgr.create_sql_dump("backup_2026_08_07.sql")
    print(f" -> Binary Backup Saved: {backup_file}")
    print(f" -> SQL Script Dump Saved: {dump_file}")

    print("\n[OK] Phase 11 Database Layer & Persistence initialized successfully!")
    print(" -> Audit log updated: logs/database.log\n")


if __name__ == "__main__":
    main()
