"""Cold-Start Recommendation Model handling new users with demographic and onboarding data."""

import pandas as pd  # type: ignore
from typing import List, Dict, Any, Optional

from src.ml.ml_utils import logger, timer_decorator
from src.ml.models.popularity_model import PopularityModel


class ColdStartModel:
    """Handles cold-start recommendations for new users using onboarding preferences and demographics."""

    def __init__(self, popularity_model: Optional[PopularityModel] = None):
        self.popularity_model = popularity_model or PopularityModel()
        self.movies_df: pd.DataFrame = pd.DataFrame()
        self.is_fitted: bool = False

    @timer_decorator
    def fit(self, movies_df: pd.DataFrame, ratings_df: Optional[pd.DataFrame] = None) -> "ColdStartModel":
        """Fits onboarding genre/country indices and underlying popularity model."""
        self.movies_df = movies_df.copy()
        self.popularity_model.fit(movies_df, ratings_df)
        self.is_fitted = True
        logger.info("ColdStartModel fitted successfully.")
        return self

    def recommend_for_new_user(
        self,
        favorite_genres: Optional[List[str]] = None,
        country: Optional[str] = None,
        top_n: int = 10,
        exclude_ids: Optional[List[str]] = None,
    ) -> List[Dict[str, Any]]:
        """Generates recommendations tailored for brand new user based on onboarding genre selections."""
        if not self.is_fitted:
            raise ValueError("ColdStartModel must be fitted before generating recommendations.")

        excluded = set(exclude_ids or [])
        fav_genres_set = set([g.lower() for g in (favorite_genres or [])])

        recs = []
        if fav_genres_set and not self.movies_df.empty:
            for _, row in self.movies_df.iterrows():
                m_id = str(row.get("id", row.get("movie_id", "")))
                if m_id in excluded:
                    continue

                m_genres = row.get("genres", [])
                if isinstance(m_genres, list):
                    m_genres_str = [g if isinstance(g, str) else g.get("name", "") for g in m_genres]
                else:
                    m_genres_str = [str(m_genres)]

                match_count = len(fav_genres_set.intersection(set([g.lower() for g in m_genres_str])))
                if match_count > 0:
                    pop_score = float(row.get("vote_average", 7.0)) * 0.1 + float(row.get("vote_count", 10)) * 0.01
                    score = match_count * 2.0 + pop_score
                    recs.append({
                        "movie_id": m_id,
                        "title": str(row.get("title", "")),
                        "score": float(score),
                        "reason": f"Matches your onboarding favorite genre preferences ({', '.join(favorite_genres or [])})"
                    })

            recs = sorted(recs, key=lambda x: float(str(x["score"])), reverse=True)[:top_n]

        # If not enough genre matches found, supplement with general popularity baseline
        if len(recs) < top_n:
            existing_ids: set[str] = set([str(r["movie_id"]) for r in recs])
            excluded.update(existing_ids)
            pop_recs = self.popularity_model.recommend(top_n=top_n - len(recs), exclude_ids=list(excluded))
            for pr in pop_recs:
                pr["reason"] = "Top Trending Cold-Start Recommendation"
                recs.append(pr)

        return recs[:top_n]
