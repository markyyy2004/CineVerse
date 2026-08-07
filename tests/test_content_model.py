"""Unit tests for Content-Based Filtering Model."""

import unittest
import pandas as pd
from src.ml.models.content_based_model import ContentBasedModel


class TestContentBasedModel(unittest.TestCase):
    """Test suite for ContentBasedModel."""

    def setUp(self):
        self.movies_df = pd.DataFrame([
            {"id": "m1", "title": "Inception", "genres": ["Sci-Fi", "Action"], "director": "Nolan"},
            {"id": "m2", "title": "Interstellar", "genres": ["Sci-Fi", "Drama"], "director": "Nolan"},
            {"id": "m3", "title": "The Dark Knight", "genres": ["Action", "Crime"], "director": "Nolan"},
            {"id": "m4", "title": "The Notebook", "genres": ["Romance", "Drama"], "director": "Cassavetes"},
        ])

        self.ratings_df = pd.DataFrame([
            {"user_id": "u1", "movie_id": "m1", "rating": 5.0},
            {"user_id": "u1", "movie_id": "m2", "rating": 4.5},
            {"user_id": "u2", "movie_id": "m4", "rating": 5.0},
        ])

        self.model = ContentBasedModel()

    def test_fit_and_recommend(self):
        self.model.fit(self.movies_df, self.ratings_df)
        self.assertTrue(self.model.is_fitted)

        recs = self.model.recommend(user_id="u1", top_n=2, exclude_ids=["m1", "m2"])
        self.assertGreater(len(recs), 0)
        # Should recommend Sci-Fi / Action Nolan film (The Dark Knight) over Notebook
        rec_ids = [r["movie_id"] for r in recs]
        self.assertIn("m3", rec_ids)


if __name__ == "__main__":
    unittest.main()
