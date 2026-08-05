# CineVerse Algorithmic Specifications

This document outlines the theoretical and technical framework for recommendation and analytics engines planned for implementation in subsequent phases.

---

## 🧠 1. Recommendation Algorithms

```text
               +----------------------------------+
               |      Recommendation Engine       |
               +----------------------------------+
                                |
        +-----------------------+-----------------------+
        |                       |                       |
        v                       v                       v
+---------------+       +---------------+       +---------------+
| Movie Recs    |       | Friend Recs   |       | Community Recs|
| (Hybrid CF &  |       | (Graph Mutual |       | (Jaccard /    |
| Content-Based)|       |  Connections) |       |  Interests)   |
+---------------+       +---------------+       +---------------+
```

### A. Movie Recommendation Engine (*Movies You Might Like*)
* **Content-Based Filtering**:
  * Calculates similarity vectors based on shared attributes:
    $$\text{Sim}(M_1, M_2) = w_g \cdot \text{Jaccard}(G_1, G_2) + w_d \cdot \mathbb{I}(D_1 = D_2) + w_a \cdot \text{Jaccard}(A_1, A_2)$$
  * Where $G$ represents Genres, $D$ represents Director, $A$ represents Actors, and $w_g, w_d, w_a$ are weighted constants.

* **Collaborative Filtering (Item-Item / User-User)**:
  * Uses Cosine Similarity / Pearson Correlation over user ratings matrix $R$:
    $$\text{Sim}(u, v) = \frac{\sum_{i \in I_{uv}} (R_{u,i} - \bar{R}_u)(R_{v,i} - \bar{R}_v)}{\sqrt{\sum_{i \in I_{uv}} (R_{u,i} - \bar{R}_u)^2} \sqrt{\sum_{i \in I_{uv}} (R_{v,i} - \bar{R}_v)^2}}$$

* **Hybrid Blend**:
  * Combines Content-Based and Collaborative scores with a dynamic weighting factor based on user activity profile depth.

---

### B. Social Friend Recommendation Engine (*People You May Know*)
* **Graph Connectivity (Adamic-Adar & Mutual Friends)**:
  * Scores candidate user $v$ for target user $u$ based on shared network neighbors $N$:
    $$\text{Score}(u, v) = \sum_{z \in N(u) \cap N(v)} \frac{1}{\log |N(z)|}$$
* **Taste Profile Alignment**:
  * Augments graph score using Jaccard Similarity of favorite genres, actors, and top-rated movies.

---

### C. Community Recommendation Engine (*Communities You Might Like*)
* **Topic Alignment**:
  * Computes overlap between community genre/director tags and user preference vectors.
* **Network Density**:
  * Prioritizes communities where target user's existing friends are active members.

---

## 📊 2. Analytics Algorithms

### A. Trending Score Algorithm
* **Time-Decayed Popularity Score**:
  $$S(m) = \frac{R(m) + w_r \cdot \text{Count}(r_m) + w_v \cdot \text{Count}(v_m)}{(T - T_0 + 2)^\gamma}$$
* Where $R(m)$ is mean rating, $r_m$ is recent reviews, $v_m$ is watchlist additions, $T - T_0$ is elapsed time, and $\gamma$ is gravity decay factor (default 1.5).

### B. User Activity Index
* Computes active engagement indices based on reviews written, ratings logged, and community participations within window $W$.
