# CineVerse — MLOps Infrastructure & Lifecycle Management

## ⚙️ MLOps Subsystem Components

```text
┌────────────────┐     ┌────────────────┐     ┌────────────────┐
│ Feature Store  │ ──> │ Model Registry │ ──> │ PredictionCache│
│ (FeatureStore) │     │(versioning.pkl)│     │(Redis/In-Mem)  │
└────────────────┘     └────────────────┘     └────────────────┘
                               │                      │
                               ▼                      ▼
                       ┌────────────────┐     ┌────────────────┐
                       │ Drift Detector │     │ Model Monitor  │
                       │ (KS-Test/PSI)  │     │(Telemetry/CTR) │
                       └────────────────┘     └────────────────┘
```

---

## 🛠️ Features & Mechanisms

1. **Feature Store (`src/mlops/feature_store.py`):** Centralized feature extraction and store for user engagement vectors and movie metadata features.
2. **Model Registry (`src/ml/model_registry.py`):** Automated model artifact versioning and persistence (`models/hybrid_model_v1.0.pkl`).
3. **Drift Detection (`src/mlops/drift_detection.py`):** Statistical data drift detection via Kolmogorov-Smirnov (KS) test and Population Stability Index (PSI) over feature distributions.
4. **Prediction Cache (`src/ml/prediction_cache.py`):** Prediction caching with configurable TTL (default: 3600 seconds) avoiding repeated matrix computations.
5. **Model Monitor (`src/mlops/model_monitor.py`):** Latency tracking, prediction count logging, and CTR calculation for model health reporting.
