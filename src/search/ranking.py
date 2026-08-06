"""Ranking Engine assigning relevance scores and ordering search results."""

from typing import List, Callable, Any, Optional
from src.search.search_utils import normalize_query


class RankingEngine:
    """Calculates weighted relevance scores for search results.

    Scoring rules:
    - Exact match: +100
    - Prefix match (starts with): +70
    - Contains match: +40
    - Popularity: +20
    - Recent relevance: +10
    """

    @staticmethod
    def calculate_score(
        query: str,
        text: str,
        popularity_value: float = 0.0,
        is_recent: bool = False,
    ) -> float:
        """Calculates numerical relevance score for an item relative to a query string."""
        norm_query = normalize_query(query)
        norm_text = normalize_query(text)

        if not norm_query or not norm_text:
            return 0.0

        score = 0.0

        # Exact match
        if norm_text == norm_query:
            score += 100.0
        # Prefix match
        elif norm_text.startswith(norm_query):
            score += 70.0
        # Contains match
        elif norm_query in norm_text:
            score += 40.0
        else:
            # Word token match check
            q_tokens = set(norm_query.split())
            t_tokens = set(norm_text.split())
            overlap = q_tokens.intersection(t_tokens)
            if overlap:
                score += 30.0 * (len(overlap) / max(len(q_tokens), 1))

        # Popularity score bonus
        if popularity_value > 0:
            score += min(20.0, popularity_value * 2.0)

        # Recent relevance bonus
        if is_recent:
            score += 10.0

        return score

    @classmethod
    def rank_items(
        cls,
        items: List[Any],
        query: str,
        text_extractor: Callable[[Any], str],
        popularity_extractor: Optional[Callable[[Any], float]] = None,
        recency_extractor: Optional[Callable[[Any], bool]] = None,
    ) -> List[Any]:
        """Ranks and sorts a list of items in descending order of relevance score."""
        if not items or not query.strip():
            return items

        scored_items = []
        for item in items:
            text = text_extractor(item)
            pop = popularity_extractor(item) if popularity_extractor else 0.0
            rec = recency_extractor(item) if recency_extractor else False
            score = cls.calculate_score(query, text, popularity_value=pop, is_recent=rec)
            scored_items.append((score, item))

        # Sort descending by score
        scored_items.sort(key=lambda x: x[0], reverse=True)
        return [item for score, item in scored_items]
