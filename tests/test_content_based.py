"""Unit tests for Content-Based Filtering Recommender."""

import unittest
from src.models.user import User
from src.models.movie import Movie
from src.recommendation.movie_recommendation.content_based_filtering import ContentBasedFilteringRecommender


class TestContentBasedFiltering(unittest.TestCase):
    """Test suite covering content-based filtering."""

    def setUp(self):
        self.movie1 = Movie(
            movie_id="M101",
            title="Interstellar",
            release_year=2014,
            duration_minutes=169,
            synopsis="",
            director_id="DIR-NOLAN",
            genre_ids=["Sci-Fi"],
            actor_ids=["ACT-RDJ"],
        )
        self.movie2 = Movie(
            movie_id="M102",
            title="Romantic Comedy",
            release_year=2020,
            duration_minutes=90,
            synopsis="",
            director_id="DIR-OTHER",
            genre_ids=["Romance"],
        )
        self.movies = [self.movie1, self.movie2]

        self.user = User(
            id="U1",
            favorite_genres=["Sci-Fi"],
            favorite_actors=["ACT-RDJ"],
            favorite_directors=["DIR-NOLAN"],
        )

    def test_content_based_score_boost(self):
        """Tests attribute matching boosts movie score."""
        recommender = ContentBasedFilteringRecommender(self.movies)
        scores = recommender.recommend(self.user)

        self.assertIn("M101", scores)
        self.assertNotIn("M102", scores)
        self.assertGreater(scores["M101"], 30.0)


if __name__ == "__main__":
    unittest.main()
