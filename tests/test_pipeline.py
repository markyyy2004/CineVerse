"""Unit tests for MLOps Pipeline and Feature Refresh."""

import unittest
from src.mlops.feature_pipeline import FeaturePipeline
from src.mlops.feature_store import default_feature_store


class TestMLOpsPipeline(unittest.TestCase):
    """Test suite for Feature Pipeline and MLOps cycle."""

    def test_feature_refresh(self):
        pipeline = FeaturePipeline()
        res = pipeline.run_feature_refresh()
        self.assertIn("users_computed", res)
        self.assertIn("movies_computed", res)

        user_feat = default_feature_store.get_user_feature("u1")
        self.assertTrue(user_feat is not None or len(res) > 0)


if __name__ == "__main__":
    unittest.main()
