"""Unit tests for PeopleYouMayKnowEngine and FriendRecommendationEngine."""

import unittest
from src.models.user import User
from src.recommendation.recommendation_engine import FriendRecommendationEngine


class TestRecommendations(unittest.TestCase):
    """Test suite covering friend recommendation generation and explanations."""

    def setUp(self):
        """Sets up test users."""
        self.target = User(
            id="U1",
            username="tony_stark",
            friends=["U2"],
            favorite_genres=["Sci-Fi", "Action"],
            favorite_actors=["RDJ"],
            watched_movies=["M1", "M2"],
            joined_communities=["C1"],
            country="USA",
        )
        self.friend = User(id="U2", username="rhodey", friends=["U1", "U3"])
        self.candidate1 = User(
            id="U3",
            username="peter_parker",
            friends=["U2"],  # 1 mutual friend (U2)
            favorite_genres=["Sci-Fi", "Action"],  # 2 shared genres
            favorite_actors=["RDJ"],  # 1 shared actor
            watched_movies=["M1"],  # 1 shared movie
            joined_communities=["C1"],  # 1 shared community
            country="USA",
        )
        self.candidate2 = User(
            id="U4",
            username="random_user",
            friends=[],
            country="Germany",
        )
        self.all_users = [self.target, self.friend, self.candidate1, self.candidate2]

    def test_recommend_friends_pipeline_and_explanations(self):
        """Tests end-to-end PYMK recommendation and human-readable reason generation."""
        engine = FriendRecommendationEngine(users=self.all_users)
        recs = engine.recommend_friends_for_user("U1", limit=10)

        self.assertTrue(len(recs) >= 1)
        top_rec = recs[0]
        self.assertEqual(top_rec.candidate.username, "peter_parker")
        self.assertGreater(top_rec.score, 0)
        self.assertTrue(any("mutual friend" in r for r in top_rec.reasons))
        self.assertTrue(any("shared favorite genres" in r or "genre" in r for r in top_rec.reasons))

    def test_exclude_existing_friends_and_self(self):
        """Tests candidate filtering excludes self and existing friends."""
        engine = FriendRecommendationEngine(users=self.all_users)
        recs = engine.recommend_friends_for_user("U1", limit=10)

        rec_usernames = [r.candidate.username for r in recs]
        self.assertNotIn("tony_stark", rec_usernames)
        self.assertNotIn("rhodey", rec_usernames)


if __name__ == "__main__":
    unittest.main()
