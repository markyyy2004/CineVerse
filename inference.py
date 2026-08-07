#!/usr/bin/env python3
"""Root CLI entrypoint for CineVerse ML Inference Engine."""

import sys
import argparse
from pathlib import Path

# Add project root to sys.path
sys.path.insert(0, str(Path(__file__).resolve().parent))

from src.ml.inference import generate_inference_recommendations

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="CineVerse ML Inference CLI")
    parser.add_argument("--user-id", default="u1", help="Target user ID")
    parser.add_argument("--top-n", type=int, default=10, help="Number of recommendations to return")
    parser.add_argument("--model-type", default="hybrid", help="Model type: hybrid, content, user_cf, item_cf, svd, popularity")
    args = parser.parse_args()

    recs = generate_inference_recommendations(user_id=args.user_id, top_n=args.top_n, model_type=args.model_type)
    import json
    print(json.dumps(recs, indent=2))
