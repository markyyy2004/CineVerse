"""Unit tests for ScoringEngine and configurable ScoringWeights."""

import unittest
from src.recommendation.similarity_engine import SimilarityBreakdown
from src.recommendation.scoring import ScoringEngine, ScoringWeights


class TestScoring(unittest.TestCase):
    """Test suite covering recommendation scoring calculations."""

    def test_weighted_scoring_calculation(self):
        """Tests calculation of total score with default weights."""
        breakdown = SimilarityBreakdown(
            mutual_friends={"U3"},
            shared_genres={"sci-fi"},
            shared_actors={"rdj"},
            shared_directors={"nolan"},
            shared_movies={"M1"},
            shared_communities={"C1"},
            same_country=True,
            same_language=True,
        )

        engine = ScoringEngine()
        score = engine.calculate_score(breakdown)

        # Expected score = 8(mutual) + 6(genre) + 7(actor) + 7(director) + 3(movie) + 5(comm) + 2(country) + 2(lang) = 40.0
        self.assertEqual(score, 40.0)

    def test_custom_scoring_weights(self):
        """Tests custom weight override."""
        custom_weights = ScoringWeights(mutual_friend_weight=20.0)
        engine = ScoringEngine(custom_weights)

        breakdown = SimilarityBreakdown(
            mutual_friends={"U3"},
            shared_genres=set(),
            shared_actors=set(),
            shared_directors=set(),
            shared_movies=set(),
            shared_communities=set(),
            same_country=False,
            same_language=False,
        )
        score = engine.calculate_score(breakdown)
        self.assertEqual(score, 20.0)


if __name__ == "__main__":
    unittest.main()
