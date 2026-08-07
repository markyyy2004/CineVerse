#!/usr/bin/env python3
"""Root CLI entrypoint for CineVerse ML Evaluation Pipeline."""

import sys
from pathlib import Path

# Add project root to sys.path
sys.path.insert(0, str(Path(__file__).resolve().parent))

from src.ml.evaluate import run_evaluation_pipeline

if __name__ == "__main__":
    run_evaluation_pipeline()
