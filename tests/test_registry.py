"""Unit tests for MLOps Model Registry and lifecycle promotion."""

import unittest
from pathlib import Path

from src.mlops.model_registry import MLOpsModelRegistry
from src.mlops.mlops_utils import ModelStage


class TestMLOpsModelRegistry(unittest.TestCase):
    """Test suite for MLOpsModelRegistry."""

    def setUp(self):
        self.test_dir = Path("tests/scratch_registry")
        self.registry = MLOpsModelRegistry(registry_dir=self.test_dir)

    def test_register_and_promote(self):
        dummy_model = {"name": "test_model"}
        record = self.registry.register_model(
            model_name="dummy_hybrid",
            model_object=dummy_model,
            metrics={"RMSE": 0.85},
            stage=ModelStage.STAGING,
            version="v1.0.0",
        )
        self.assertEqual(record["version"], "v1.0.0")
        self.assertEqual(record["stage"], "Staging")

        promoted = self.registry.promote_model_to_stage(
            model_name="dummy_hybrid", version="v1.0.0", target_stage=ModelStage.PRODUCTION
        )
        self.assertEqual(promoted["stage"], "Production")

        prod_info = self.registry.get_production_model_info("dummy_hybrid")
        self.assertIsNotNone(prod_info)
        self.assertEqual(prod_info["version"], "v1.0.0")


if __name__ == "__main__":
    unittest.main()
