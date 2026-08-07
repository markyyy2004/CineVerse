"""Unit tests for Matrix Factorization SVD Model."""

import unittest
import pandas as pd
from src.ml.models.matrix_factorization import MatrixFactorizationModel


class TestSVDModel(unittest.TestCase):
    """Test suite for SVD Matrix Factorization model."""

    def setUp(self):
        self.users_df = pd.DataFrame([{"user_id": "u1"}, {"user_id": "u2"}, {"user_id": "u3"}])
        self.movies_df = pd.DataFrame([{"id": "m1"}, {"id": "m2"}, {"id": "m3"}])
        self.ratings_df = pd.DataFrame([
            {"user_id": "u1", "movie_id": "m1", "rating": 5.0},
            {"user_id": "u1", "movie_id": "m2", "rating": 2.0},
            {"user_id": "u2", "movie_id": "m1", "rating": 4.5},
            {"user_id": "u2", "movie_id": "m3", "rating": 5.0},
            {"user_id": "u3", "movie_id": "m2", "rating": 1.0},
        ])

        self.model = MatrixFactorizationModel(n_factors=5, n_epochs=5)

    def test_fit_predict_recommend(self):
        self.model.fit(self.users_df, self.movies_df, self.ratings_df)
        self.assertTrue(self.model.is_fitted)

        rating = self.model.predict_rating(user_id="u1", movie_id="m3")
        self.assertGreaterEqual(rating, 1.0)
        self.assertLessEqual(rating, 5.0)

        recs = self.model.recommend(user_id="u1", top_n=2, exclude_ids=["m1"])
        self.assertGreater(len(recs), 0)


if __name__ == "__main__":
    unittest.main()
