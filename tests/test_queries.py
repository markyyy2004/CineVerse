"""Unit tests for QueryBuilder and Query performance benchmarks."""

import time
import unittest
from src.database.connection import DatabaseConnection
from src.database.database_manager import DatabaseManager
from src.database.migrations import MigrationManager
from src.database.query_builder import QueryBuilder


class TestQueries(unittest.TestCase):
    """Test suite for QueryBuilder and performance benchmarks."""

    def setUp(self):
        """Sets up in-memory database with migrations."""
        self.conn_mgr = DatabaseConnection(db_type="sqlite", db_path=":memory:")
        self.db = DatabaseManager(self.conn_mgr)
        self.migration_mgr = MigrationManager(self.db)
        self.migration_mgr.run_migrations()

    def test_query_builder_sql_generation(self):
        """Tests QueryBuilder fluent API for generating SELECT queries."""
        qb = QueryBuilder("sqlite")
        sql, params = (
            qb.select("id", "title", "average_rating")
              .from_table("movies")
              .where("release_year >= ?", 2020)
              .where("average_rating >= ?", 4.0)
              .order_by("average_rating", "DESC")
              .limit(10)
              .offset(0)
              .build()
        )

        self.assertIn("SELECT id, title, average_rating FROM movies", sql)
        self.assertIn("WHERE release_year >= ? AND average_rating >= ?", sql)
        self.assertIn("ORDER BY average_rating DESC", sql)
        self.assertIn("LIMIT 10 OFFSET 0", sql)
        self.assertEqual(params, (2020, 4.0))

    def test_query_performance_benchmarks(self):
        """Verifies performance goal requirements: Insert Rating < 50ms, Query < 100ms."""
        self.db.execute_query("INSERT INTO users (id, username, full_name) VALUES ('u1', 'alice', 'Alice');")
        self.db.execute_query("INSERT INTO movies (id, title) VALUES ('m1', 'Inception');")

        # 1. Rating insert < 50 ms
        t0 = time.time()
        self.db.execute_query("INSERT INTO ratings (id, user_id, movie_id, score) VALUES ('r1', 'u1', 'm1', 4.5);")
        insert_duration_ms = (time.time() - t0) * 1000.0
        self.assertLess(insert_duration_ms, 50.0, f"Insert rating duration ({insert_duration_ms:.2f}ms) exceeded 50ms!")

        # 2. Search query < 100 ms
        t1 = time.time()
        res = self.db.fetch_all("SELECT * FROM movies WHERE title LIKE ?", ("%Inception%",))
        query_duration_ms = (time.time() - t1) * 1000.0
        self.assertLess(query_duration_ms, 100.0, f"Query duration ({query_duration_ms:.2f}ms) exceeded 100ms!")
        self.assertEqual(len(res), 1)


if __name__ == "__main__":
    unittest.main()
