"""Machine Learning utilities, logging setup, seed management, array operations, and sklearn fallback wrappers."""

import logging
import random
import time
from functools import wraps
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional, Tuple, Union

import numpy as np
from scipy.sparse import csr_matrix  # type: ignore


def setup_ml_logger(log_file: Optional[Path] = None) -> logging.Logger:
    """Configures and returns a dedicated logger writing to logs/ml.log and console."""
    log_path = log_file or Path("logs/ml.log")
    log_path.parent.mkdir(parents=True, exist_ok=True)

    logger = logging.getLogger("cineverse_ml")
    logger.setLevel(logging.INFO)

    if not logger.handlers:
        formatter = logging.Formatter(
            "[%(asctime)s] [%(levelname)s] [%(name)s] %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S",
        )

        file_handler = logging.FileHandler(log_path, encoding="utf-8")
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)

        console_handler = logging.StreamHandler()
        console_handler.setFormatter(formatter)
        logger.addHandler(console_handler)

    return logger


logger = setup_ml_logger()


def set_seed(seed: int = 42) -> None:
    """Sets global random seed for reproducibility across random, numpy, and scipy operations."""
    random.seed(seed)
    np.random.seed(seed)
    logger.info(f"Global random seed set to {seed}")


def timer_decorator(func: Callable[..., Any]) -> Callable[..., Any]:
    """Decorator to measure and log execution runtime of ML pipeline steps."""

    @wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        start_time = time.time()
        result = func(*args, **kwargs)
        elapsed = time.time() - start_time
        logger.info(f"Executed {func.__name__} in {elapsed:.3f} seconds.")
        return result

    return wrapper


def min_max_normalize(
    values: Union[List[float], np.ndarray], target_min: float = 0.0, target_max: float = 1.0
) -> np.ndarray:
    """Rescales array values into [target_min, target_max] range."""
    arr = np.asarray(values, dtype=np.float64)
    if arr.size == 0:
        return arr
    min_val, max_val = np.min(arr), np.max(arr)
    if np.isclose(max_val, min_val):
        return np.full_like(arr, (target_min + target_max) / 2.0)
    scaled = (arr - min_val) / (max_val - min_val)
    return scaled * (target_max - target_min) + target_min


def safe_cosine_similarity(a: Any, b: Optional[Any] = None) -> np.ndarray:
    """Computes cosine similarity with fallback if scikit-learn is missing."""
    try:
        from sklearn.metrics.pairwise import cosine_similarity  # type: ignore
        return cosine_similarity(a, b)
    except (ImportError, ModuleNotFoundError):
        if hasattr(a, "toarray"):
            arr_a = a.toarray()
        else:
            arr_a = np.asarray(a, dtype=np.float64)

        if b is None:
            arr_b = arr_a
        else:
            if hasattr(b, "toarray"):
                arr_b = b.toarray()
            else:
                arr_b = np.asarray(b, dtype=np.float64)

        norm_a = np.linalg.norm(arr_a, axis=1, keepdims=True)
        norm_b = np.linalg.norm(arr_b, axis=1, keepdims=True)
        norm_a[norm_a == 0] = 1.0
        norm_b[norm_b == 0] = 1.0
        return np.dot(arr_a / norm_a, (arr_b / norm_b).T)


def compute_tfidf_matrix(corpus: List[str], max_features: int = 5000) -> csr_matrix:
    """Computes TF-IDF matrix with fallback if scikit-learn is missing."""
    try:
        from sklearn.feature_extraction.text import TfidfVectorizer  # type: ignore
        return TfidfVectorizer(max_features=max_features, stop_words="english").fit_transform(corpus)
    except (ImportError, ModuleNotFoundError):
        stopwords = {"the", "and", "for", "with", "that", "this", "from", "are", "was"}
        vocab: Dict[str, int] = {}
        for doc in corpus:
            for word in str(doc).split():
                w = word.lower()
                if len(w) > 2 and w not in stopwords:
                    vocab[w] = vocab.get(w, 0) + 1

        top_words = [w for w, _ in sorted(vocab.items(), key=lambda x: x[1], reverse=True)[:max_features]]
        if not top_words:
            return csr_matrix(np.zeros((len(corpus), 1), dtype=np.float32))

        word2idx = {w: i for i, w in enumerate(top_words)}
        matrix = np.zeros((len(corpus), len(top_words)), dtype=np.float32)

        for i, doc in enumerate(corpus):
            words = str(doc).split()
            for w in words:
                w_l = w.lower()
                if w_l in word2idx:
                    matrix[i, word2idx[w_l]] += 1.0

        return csr_matrix(matrix)
