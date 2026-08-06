"""Unit tests for SimilarityEngine multi-feature calculations."""

import unittest
from src.models.user import User
from src.recommendation.similarity_engine import SimilarityEngine


class TestSimilarityEngine(unittest.TestCase):
    """Test suite covering similarity feature extraction."""

    def setUp(self):
        """Sets up test users."""
        self.user1 = User(
            id="U1",
            username="tony",
            friends=["U3", "U4"],
            favorite_genres=["Sci-Fi", "Action"],
            favorite_actors=["RDJ"],
            favorite_directors=["Nolan"],
            watched_movies=["M101", "M102"],
            joined_communities=["C1"],
            country="USA",
            language="English",
        )
        self.user2 = User(
            id="U2",
            username="steve",
            friends=["U3", "U5"],
            favorite_genres=["Sci-Fi", "Drama"],
            favorite_actors=["RDJ", "Evans"],
            favorite_directors=["Nolan"],
            watched_movies=["M101", "M103"],
            joined_communities=["C1", "C2"],
            country="USA",
            language="English",
        )

    def test_similarity_breakdown(self):
        """Tests similarity breakdown calculations."""
        breakdown = SimilarityEngine.calculate_similarity(self.user1, self.user2)

        self.assertEqual(breakdown.mutual_friends, {"U3"})
        self.assertIn("sci-fi", breakdown.shared_genres)
        self.assertIn("rdj", breakdown.shared_actors)
        self.assertIn("nolan", breakdown.shared_directors)
        self.assertEqual(breakdown.shared_movies, {"M101"})
        self.assertEqual(breakdown.shared_communities, {"C1"})
        self.assertTrue(breakdown.same_country)
        self.assertTrue(breakdown.same_language)


if __name__ == "__main__":
    unittest.main()
