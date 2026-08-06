"""Unit tests for SearchCache and AutocompleteEngine."""

import unittest
import time
from src.search.search_cache import SearchCache
from src.search.autocomplete import AutocompleteEngine


class TestCacheAndAutocomplete(unittest.TestCase):
    """Test suite covering query caching and autocomplete trie suggestions."""

    def test_search_cache_store_and_retrieve(self):
        """Tests cache hits, misses, and invalidations."""
        cache = SearchCache(ttl_seconds=10)
        cache.set("movie", "Interstellar", ["Movie1", "Movie2"])

        cached_val = cache.get("movie", "Interstellar")
        self.assertEqual(cached_val, ["Movie1", "Movie2"])

        miss_val = cache.get("movie", "NonExistent")
        self.assertIsNone(miss_val)

        cache.invalidate("movie")
        self.assertIsNone(cache.get("movie", "Interstellar"))

    def test_autocomplete_trie(self):
        """Tests Trie-based autocomplete suggestions."""
        ac = AutocompleteEngine()
        ac.insert("Interstellar")
        ac.insert("Interview with the Vampire")
        ac.insert("Inception")
        ac.insert("The Dark Knight")

        suggestions = ac.get_suggestions("Inter", limit=5)
        self.assertIn("Interstellar", suggestions)
        self.assertIn("Interview with the Vampire", suggestions)
        self.assertNotIn("The Dark Knight", suggestions)


if __name__ == "__main__":
    unittest.main()
