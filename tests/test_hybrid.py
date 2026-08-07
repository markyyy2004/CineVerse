"""Unit tests for Hybrid Ensemble Recommendation Model."""

import unittest
import pandas as pd
from src.ml.models.hybrid_model import HybridModel


class TestHybridModel(unittest.TestCase):
    """Test suite for HybridModel."""

    def setUp(self):
        self.users_df = pd.DataFrame([{"user_id": "u1"}, {"user_id": "u2"}])
        self.movies_df = pd.DataFrame([
            {"id": "m1", "title": "Inception", "genres": ["Sci-Fi"]},
            {"id": "m2", "title": "Interstellar", "genres": ["Sci-Fi"]},
            {"id": "m3", "title": "Dunkirk", "genres": ["War"]},
        ])
        self.ratings_df = pd.DataFrame([
            {"user_id": "u1", "movie_id": "m1", "rating": 5.0},
            {"user_id": "u2", "movie_id": "m2", "rating": 4.5},
        ])

        self.model = HybridModel()

    def test_fit_and_hybrid_recommend(self):
        self.model.fit(self.users_df, self.movies_df, self.ratings_df)
        self.assertTrue(self.model.is_fitted)

        recs = self.model.recommend(user_id="u1", top_n=2, exclude_ids=["m1"])
        self.assertGreater(len(recs), 0)
        self.assertIn("reason", recs[0])
        self.assertIn("confidence", recs[0])


if __name__ == "__main__":
    unittest.main()
