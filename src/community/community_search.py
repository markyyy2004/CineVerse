"""Community search module for filtering and searching communities."""

from typing import List, Optional
from src.models.community import Community
from src.search.search_utils import normalize_query


class CommunitySearch:
    """Provides keyword and category search over Community entities."""

    def __init__(self, communities: Optional[List[Community]] = None):
        self.communities = communities or []

    def search(self, query: str, category_filter: Optional[str] = None) -> List[Community]:
        norm_query = normalize_query(query)
        candidates = self.communities

        if norm_query:
            matched = []
            for c in candidates:
                name_norm = normalize_query(c.name)
                desc_norm = normalize_query(c.description)
                cat_norm = normalize_query(c.category)
                if norm_query in name_norm or norm_query in desc_norm or norm_query in cat_norm:
                    matched.append(c)
            candidates = matched

        if category_filter:
            cat_target = category_filter.lower()
            candidates = [c for c in candidates if c.category.lower() == cat_target]

        candidates.sort(key=lambda c: c.member_count, reverse=True)
        return candidates
