"""Unit tests for HybridRecommender and MovieRecommendationEngine."""

import unittest
from src.models.user import User
from src.models.movie import Movie
from src.recommendation.movie_recommendation.movie_recommendation_engine import MovieRecommendationEngine


class TestHybridRecommendation(unittest.TestCase):
    """Test suite covering hybrid movie recommendation pipeline."""

    def setUp(self):
        self.movie1 = Movie("M101", "Interstellar", 2014, 169, "", "DIR-1", genre_ids=["Sci-Fi"], average_rating=8.7)
        self.movie2 = Movie("M102", "Inception", 2010, 148, "", "DIR-1", genre_ids=["Sci-Fi"], average_rating=8.8)
        self.movie3 = Movie("M103", "The Dark Knight", 2008, 152, "", "DIR-1", genre_ids=["Action"], average_rating=9.0)
        self.movies = [self.movie1, self.movie2, self.movie3]

        self.user = User(
            id="U1",
            username="tony",
            watched_movies=["M101"],
            favorite_genres=["Sci-Fi"],
            favorite_directors=["DIR-1"],
        )
        self.users = [self.user]

    def test_hybrid_movie_recommendations_and_explanations(self):
        """Tests end-to-end hybrid movie recommendation and reason generation."""
        engine = MovieRecommendationEngine(users=self.users, movies=self.movies)
        recs = engine.recommend_movies_for_user("U1", limit=10)

        self.assertTrue(len(recs) >= 1)
        top_rec = recs[0]
        self.assertNotEqual(top_rec.movie.movie_id, "M101")  # Watched movie excluded
        self.assertGreater(top_rec.score, 0.0)
        self.assertTrue(len(top_rec.reasons) > 0)


if __name__ == "__main__":
    unittest.main()
