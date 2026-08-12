# CineVerse Model Registry & Artifacts

This directory contains trained model artifacts (.pkl) and model registry metadata tracked by the MLOps pipeline.

---

## 🧠 Model Artifacts & Algorithms

- **Popularity Model (`popularity_model_v1.0.pkl`)**: Global weighted rating ranking model.
- **Content-Based Model (`content_model_v1.0.pkl`)**: Cosine similarity matrices computed over TF-IDF metadata vectors.
- **User-Based Collaborative Filtering (`user_cf_model_v1.0.pkl`)**: User neighborhood similarity matrix.
- **Item-Based Collaborative Filtering (`item_cf_model_v1.0.pkl`)**: Item interaction similarity matrix.
- **SVD Matrix Factorization (`svd_model_v1.0.pkl`)**: Latent factor matrix decomposition.
- **Hybrid Ensemble (`hybrid_model_v1.0.pkl`)**: Weighted ensemble combining Content-Based and SVD predictions.

---

## 🛠️ Model Training & Artifact Generation

To train new model versions and register artifacts locally:

```bash
# Execute model training pipeline
python train.py
```

Model artifacts are serialized via `joblib` / `pickle` and versioned in `models/` with metadata recorded in `models/registry_metadata.json`. Model binary files (`*.pkl`) are excluded from Git version control via `.gitignore`.
