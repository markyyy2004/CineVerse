"""Unit tests for Collaborative Filtering Recommender."""

import unittest
from src.models.user import User
from src.models.movie import Movie
from src.recommendation.movie_recommendation.collaborative_filtering import CollaborativeFilteringRecommender


class TestCollaborativeFiltering(unittest.TestCase):
    """Test suite covering collaborative filtering."""

    def setUp(self):
        self.movie1 = Movie("M101", "Interstellar", 2014, 169, "", "D1")
        self.movie2 = Movie("M102", "Inception", 2010, 148, "", "D1")
        self.movie3 = Movie("M103", "Oppenheimer", 2023, 180, "", "D1")
        self.movie4 = Movie("M104", "Dunkirk", 2017, 106, "", "D1")
        self.movies = [self.movie1, self.movie2, self.movie3, self.movie4]

        # User A and User B share M101 and M102. User B also watched M103.
        self.userA = User(id="U1", username="tony", watched_movies=["M101", "M102"])
        self.userB = User(id="U2", username="bruce", watched_movies=["M101", "M102", "M103"])
        self.users = [self.userA, self.userB]

    def test_collaborative_recommendation_scores(self):
        """Tests collaborative filtering suggests M103 to userA from userB."""
        recommender = CollaborativeFilteringRecommender(self.users, self.movies)
        scores = recommender.recommend(self.userA)

        self.assertIn("M103", scores)
        self.assertNotIn("M101", scores)
        self.assertGreater(scores["M103"], 0.0)


if __name__ == "__main__":
    unittest.main()
