"""Unit tests for the DataLoader and CacheManager modules."""

import json
import shutil
import tempfile
import unittest
from pathlib import Path

from src.data_loader.cache import CacheManager
from src.data_loader.exceptions import CorruptedFileError, DatasetNotFoundError
from src.data_loader.file_loader import FileLoader
from src.data_loader.loader import DataLoader


class TestDataLoader(unittest.TestCase):
    """Test suite for DataLoader DAL module."""

    def setUp(self) -> None:
        """Creates a temporary test directory."""
        self.test_dir = Path(tempfile.mkdtemp())
        self.loader = DataLoader(data_dir=self.test_dir, use_cache=True)

    def tearDown(self) -> None:
        """Cleans up temporary directory."""
        shutil.rmtree(self.test_dir)

    def test_file_not_found(self) -> None:
        """Tests that loading a non-existent file raises DatasetNotFoundError."""
        with self.assertRaises(DatasetNotFoundError):
            self.loader.load_users()

    def test_corrupted_json(self) -> None:
        """Tests that loading malformed JSON raises CorruptedFileError."""
        bad_file = self.test_dir / "users.json"
        bad_file.write_text("{malformed json content", encoding="utf-8")

        with self.assertRaises(CorruptedFileError):
            self.loader.load_users(validate=False)

    def test_load_and_cache(self) -> None:
        """Tests dataset loading, caching hits, and force_reload."""
        user_file = self.test_dir / "users.json"
        dummy_users = [
            {
                "id": 1,
                "username": "johndoe",
                "full_name": "John Doe",
                "age": 25,
            }
        ]
        user_file.write_text(json.dumps(dummy_users), encoding="utf-8")

        # Initial load -> Cache Miss -> Read file
        users1 = self.loader.load_users(validate=False)
        self.assertEqual(len(users1), 1)

        # Modify file on disk without clearing cache
        dummy_users.append({"id": 2, "username": "janedoe", "full_name": "Jane Doe", "age": 28})
        user_file.write_text(json.dumps(dummy_users), encoding="utf-8")

        # Second load -> Cache Hit -> Return old cached data
        users2 = self.loader.load_users(validate=False)
        self.assertEqual(len(users2), 1)

        # Force reload -> Bypass Cache -> Read updated file
        users3 = self.loader.load_users(validate=False, force_reload=True)
        self.assertEqual(len(users3), 2)

    def test_clear_cache_and_reload(self) -> None:
        """Tests cache clearing and reload_data routines."""
        movie_file = self.test_dir / "movies.json"
        dummy_movies = [
            {
                "id": 101,
                "title": "Interstellar",
                "director_id": 1,
                "actor_ids": [1],
                "genre_ids": [1],
                "runtime": 169,
                "imdb_rating": 8.6,
            }
        ]
        movie_file.write_text(json.dumps(dummy_movies), encoding="utf-8")

        movies = self.loader.load_movies(validate=False)
        self.assertEqual(len(movies), 1)
        self.assertTrue(self.loader.cache.has("movies"))

        self.loader.clear_cache()
        self.assertFalse(self.loader.cache.has("movies"))

    def test_save_dataset(self) -> None:
        """Tests saving dataset back to file and updating cache."""
        new_actors = [{"id": 1, "name": "Tom Hanks"}]
        self.loader.save_dataset("actors", new_actors)

        saved_file = self.test_dir / "actors.json"
        self.assertTrue(saved_file.exists())

        loaded_actors = self.loader.load_actors(validate=False)
        self.assertEqual(loaded_actors[0]["name"], "Tom Hanks")


class TestCacheManager(unittest.TestCase):
    """Test suite for CacheManager class."""

    def setUp(self) -> None:
        self.cache = CacheManager()

    def test_cache_operations(self) -> None:
        """Tests set, get, has, invalidate, clear, size."""
        self.assertFalse(self.cache.has("test"))
        self.cache.set("test", [1, 2, 3])
        self.assertTrue(self.cache.has("test"))
        self.assertEqual(self.cache.get("test"), [1, 2, 3])
        self.assertEqual(self.cache.size(), 1)

        self.cache.invalidate("test")
        self.assertFalse(self.cache.has("test"))
        self.assertEqual(self.cache.size(), 0)


if __name__ == "__main__":
    unittest.main()
