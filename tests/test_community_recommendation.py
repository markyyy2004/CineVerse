"""Unit tests for CommunityRecommendationEngine."""

import unittest
from src.models.user import User
from src.models.community import Community
from src.community.community_recommendation import CommunityRecommendationEngine


class TestCommunityRecommendation(unittest.TestCase):
    """Test suite covering community recommendations."""

    def setUp(self):
        self.user = User(
            id="U1",
            username="tony",
            favorite_genres=["Sci-Fi"],
            favorite_actors=["RDJ"],
            favorite_directors=["Nolan"],
            friends=["U2"],
        )
        self.comm1 = Community(
            community_id="C1",
            name="Marvel Fans",
            description="",
            creator_id="U2",
            category="Marvel",
            genres=["Sci-Fi"],
            favorite_actors=["RDJ"],
            members=["U2"],
        )
        self.comm2 = Community(
            community_id="C2",
            name="Romantic Drama",
            description="",
            creator_id="U3",
            category="Romance",
            genres=["Romance"],
        )
        self.communities = [self.comm1, self.comm2]

    def test_community_recommendation_scoring(self):
        """Tests user similarity matching for community recommendations."""
        engine = CommunityRecommendationEngine()
        recs = engine.recommend(self.user, self.communities, limit=5)

        self.assertTrue(len(recs) >= 1)
        top_rec = recs[0]
        self.assertEqual(top_rec.community.name, "Marvel Fans")
        self.assertGreater(top_rec.score, 0.0)
        self.assertTrue(len(top_rec.reasons) > 0)


if __name__ == "__main__":
    unittest.main()
