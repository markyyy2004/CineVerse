#!/usr/bin/env python3
"""Root CLI entrypoint for CineVerse ML Training Pipeline."""

import sys
from pathlib import Path

# Add project root to sys.path
sys.path.insert(0, str(Path(__file__).resolve().parent))

from src.ml.train import run_training_pipeline

if __name__ == "__main__":
    run_training_pipeline()
