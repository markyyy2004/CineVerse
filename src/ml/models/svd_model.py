"""SVD Model wrapper class exposing scikit-learn and Surprise compatible interface."""

from typing import List, Dict, Any, Optional
import pandas as pd  # type: ignore

from src.ml.models.matrix_factorization import MatrixFactorizationModel


class SVDModel(MatrixFactorizationModel):
    """SVD Matrix Factorization wrapper class for CineVerse Machine Learning Subsystem."""

    def __init__(self, n_factors: int = 20, lr: float = 0.005, reg: float = 0.02, n_epochs: int = 25):
        super().__init__(n_factors=n_factors, lr=lr, reg=reg, n_epochs=n_epochs)
