"""Unit tests for User-Based Collaborative Filtering Model."""

import unittest
import pandas as pd
from src.ml.models.user_based_cf import UserBasedCFModel


class TestUserBasedCFModel(unittest.TestCase):
    """Test suite for UserBasedCFModel."""

    def setUp(self):
        self.users_df = pd.DataFrame([{"user_id": "u1"}, {"user_id": "u2"}, {"user_id": "u3"}])
        self.movies_df = pd.DataFrame([{"id": "m1"}, {"id": "m2"}, {"id": "m3"}, {"id": "m4"}])
        self.ratings_df = pd.DataFrame([
            {"user_id": "u1", "movie_id": "m1", "rating": 5.0},
            {"user_id": "u1", "movie_id": "m2", "rating": 4.0},
            {"user_id": "u2", "movie_id": "m1", "rating": 5.0},
            {"user_id": "u2", "movie_id": "m2", "rating": 4.5},
            {"user_id": "u2", "movie_id": "m3", "rating": 5.0},
            {"user_id": "u3", "movie_id": "m4", "rating": 5.0},
        ])

        self.model = UserBasedCFModel(k_neighbors=2)

    def test_fit_predict_recommend(self):
        self.model.fit(self.users_df, self.movies_df, self.ratings_df)
        self.assertTrue(self.model.is_fitted)

        pred_rating = self.model.predict_rating(user_id="u1", movie_id="m3")
        self.assertGreater(pred_rating, 1.0)
        self.assertLessEqual(pred_rating, 5.0)

        recs = self.model.recommend(user_id="u1", top_n=2, exclude_ids=["m1", "m2"])
        self.assertGreaterEqual(len(recs), 1)
        self.assertEqual(recs[0]["movie_id"], "m3")


if __name__ == "__main__":
    unittest.main()
