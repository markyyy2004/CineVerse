"""Unit tests for MovieSearchModule and UniversalSearchEngine movie queries."""

import unittest
from src.models.movie import Movie
from src.search.movie_search import MovieSearchModule
from src.search.search_engine import UniversalSearchEngine
from src.search.filters import MovieFilter


class TestMovieSearch(unittest.TestCase):
    """Test suite covering movie search functionality."""

    def setUp(self):
        """Sets up test dataset of movie instances."""
        self.movie1 = Movie(
            movie_id="101",
            title="Interstellar",
            release_year=2014,
            duration_minutes=169,
            synopsis="A team of explorers travel through a wormhole in space.",
            director_id="DIR-1",
            genre_ids=["Sci-Fi", "Adventure"],
            average_rating=8.7,
        )
        self.movie2 = Movie(
            movie_id="102",
            title="Inception",
            release_year=2010,
            duration_minutes=148,
            synopsis="A thief who steals corporate secrets through dream-sharing technology.",
            director_id="DIR-1",
            genre_ids=["Sci-Fi", "Action"],
            average_rating=8.8,
        )
        self.movie3 = Movie(
            movie_id="103",
            title="The Dark Knight",
            release_year=2008,
            duration_minutes=152,
            synopsis="Batman faces the Joker in Gotham City.",
            director_id="DIR-1",
            genre_ids=["Action", "Drama"],
            average_rating=9.0,
        )
        self.movies = [self.movie1, self.movie2, self.movie3]

    def test_movie_exact_and_partial_search(self):
        """Tests exact and partial title matching."""
        module = MovieSearchModule(self.movies)

        # Exact match
        exact_results = module.search("Interstellar")
        self.assertTrue(len(exact_results) >= 1)
        self.assertEqual(exact_results[0].title, "Interstellar")

        # Partial match
        partial_results = module.search("Inter")
        self.assertEqual(len(partial_results), 1)
        self.assertEqual(partial_results[0].title, "Interstellar")

    def test_movie_genre_filtering(self):
        """Tests filtering movies by genre."""
        engine = UniversalSearchEngine()
        engine.load_catalog(movies=self.movies)

        scifi_movies = engine.search_movies("", filters=MovieFilter(genre_id="Sci-Fi"))
        self.assertEqual(len(scifi_movies), 2)

    def test_movie_rating_filtering(self):
        """Tests filtering movies by minimum rating score."""
        module = MovieSearchModule(self.movies)
        high_rated = module.search("", filters=MovieFilter(min_rating=8.9))
        self.assertEqual(len(high_rated), 1)
        self.assertEqual(high_rated[0].title, "The Dark Knight")


if __name__ == "__main__":
    unittest.main()
