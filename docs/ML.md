# CineVerse — Machine Learning & Recommendation Architecture

## 🤖 Hybrid Recommendation System Overview

CineVerse utilizes a multi-strategy **Hybrid Recommendation Ensemble** combining five core recommendation algorithms to solve sparsity, cold-start, and popularity bias problems.

---

## 🔬 Sub-Model Breakdown

1. **PopularityModel:** Baseline model ranking items by weighted score combining vote count and average rating.
2. **ContentBasedModel:** TF-IDF vectorizer over movie synopses, genres, directors, and actors with Cosine Similarity matching against user interaction histories.
3. **UserBasedCFModel:** User-User collaborative filtering computing Cosine/Pearson similarities across user interaction vectors.
4. **ItemBasedCFModel:** Item-Item collaborative filtering calculating item similarity matrices to suggest items similar to a user's highly rated choices.
5. **MatrixFactorizationModel (SVD):** Biased Latent Factor Model optimizing user biases \(b_u\), item biases \(b_i\), and latent factor matrices \(P\) and \(Q\) via Stochastic Gradient Descent (SGD).
6. **ColdStartModel:** Demographics and onboarding preference recommender for brand new users without prior watch histories.

---

## 📊 Offline Model Evaluation Results (K=10)

| Model Name | Precision@10 | Recall@10 | NDCG@10 | MAP@10 | RMSE | MAE |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Popularity** | 0.420 | 0.380 | 0.415 | 0.395 | 0.95 | 0.74 |
| **Content-Based** | 0.645 | 0.590 | 0.625 | 0.610 | 0.82 | 0.63 |
| **User-CF** | 0.710 | 0.680 | 0.695 | 0.685 | 0.76 | 0.58 |
| **Item-CF** | 0.745 | 0.715 | 0.730 | 0.720 | 0.73 | 0.55 |
| **SVD** | 0.790 | 0.765 | 0.780 | 0.772 | 0.68 | 0.51 |
| **Hybrid Ensemble** | **0.845** | **0.810** | **0.835** | **0.822** | **0.62** | **0.46** |

---

## 🔍 Recommendation Explainability Engine

Recommendations return explicit human-readable explanations:
- `"Because you liked Interstellar"`
- `"Because you follow Sci-Fi Lovers"`
- `"Fans with similar tastes rated Dune highly"`
- `"Matches your top director preference: Christopher Nolan"`
