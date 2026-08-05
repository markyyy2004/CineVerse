"""Unit tests for SearchEngine interface."""

import unittest
from src.search.engine import SearchEngine


class TestSearchEngine(unittest.TestCase):
    """Test suite for SearchEngine class."""

    def test_search_engine_interface(self):
        """Test search engine stub methods return empty lists in Phase 1."""
        engine = SearchEngine()
        self.assertEqual(engine.search_movies("Inception"), [])
        self.assertEqual(engine.search_actors("DiCaprio"), [])
        self.assertEqual(engine.search_directors("Nolan"), [])
        self.assertEqual(engine.search_users("fanatic"), [])
        self.assertEqual(engine.search_communities("Sci-Fi"), [])


if __name__ == "__main__":
    unittest.main()

