"""Unit tests for RankingEngine weighted relevance scoring."""

import unittest
from src.search.ranking import RankingEngine


class TestRanking(unittest.TestCase):
    """Test suite covering RankingEngine score calculation and result sorting."""

    def test_ranking_score_rules(self):
        """Tests exact match (+100), prefix match (+70), and contains match (+40)."""
        exact_score = RankingEngine.calculate_score("Interstellar", "Interstellar")
        prefix_score = RankingEngine.calculate_score("Inter", "Interstellar")
        contains_score = RankingEngine.calculate_score("stell", "Interstellar")

        self.assertGreater(exact_score, prefix_score)
        self.assertGreater(prefix_score, contains_score)
        self.assertGreater(contains_score, 0)

    def test_rank_items_sorting(self):
        """Tests ordering list of titles by query relevance."""
        items = ["Interview with the Vampire", "Interstellar", "Dark Knight"]
        ranked = RankingEngine.rank_items(
            items=items,
            query="Interstellar",
            text_extractor=lambda x: x,
        )
        self.assertEqual(ranked[0], "Interstellar")
        self.assertEqual(ranked[1], "Interview with the Vampire")


if __name__ == "__main__":
    unittest.main()
