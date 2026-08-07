"""Unit tests for Item-Based Collaborative Filtering Model."""

import unittest
import pandas as pd
from src.ml.models.item_based_cf import ItemBasedCFModel


class TestItemBasedCFModel(unittest.TestCase):
    """Test suite for ItemBasedCFModel."""

    def setUp(self):
        self.users_df = pd.DataFrame([{"user_id": "u1"}, {"user_id": "u2"}, {"user_id": "u3"}])
        self.movies_df = pd.DataFrame([{"id": "m1"}, {"id": "m2"}, {"id": "m3"}])
        self.ratings_df = pd.DataFrame([
            {"user_id": "u1", "movie_id": "m1", "rating": 5.0},
            {"user_id": "u1", "movie_id": "m2", "rating": 5.0},
            {"user_id": "u2", "movie_id": "m1", "rating": 4.5},
            {"user_id": "u2", "movie_id": "m2", "rating": 4.5},
            {"user_id": "u3", "movie_id": "m3", "rating": 5.0},
        ])

        self.model = ItemBasedCFModel(k_neighbors=2)

    def test_fit_and_recommend(self):
        self.model.fit(self.users_df, self.movies_df, self.ratings_df)
        self.assertTrue(self.model.is_fitted)

        recs = self.model.recommend(user_id="u1", top_n=2)
        self.assertIsInstance(recs, list)


if __name__ == "__main__":
    unittest.main()
