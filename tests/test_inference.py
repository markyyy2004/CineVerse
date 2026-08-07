"""Unit tests for ML Inference Service."""

import unittest
from src.ml.inference import generate_inference_recommendations
from src.ml.recommendation_service import default_ml_service


class TestInference(unittest.TestCase):
    """Test suite for ML inference engine."""

    def test_inference_recommendations(self):
        recs = generate_inference_recommendations(user_id="u1", top_n=5, model_type="popularity")
        self.assertIsInstance(recs, list)
        self.assertGreater(len(recs), 0)

    def test_explanation_endpoint(self):
        explanation = default_ml_service.get_recommendation_explanation("u1", "m1")
        self.assertIn("user_id", explanation)
        self.assertIn("explanation", explanation)


if __name__ == "__main__":
    unittest.main()
