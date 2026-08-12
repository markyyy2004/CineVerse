"""Community-based movie recommendation module."""

from typing import List, Dict, Set
from collections import Counter
from src.models.user import User
from src.models.movie import Movie


class CommunityRecommender:
    """Recommends movies popular among fellow community members."""

    def __init__(self, users: List[User], movies: List[Movie]):
        self.users = users
        self.movies_by_id = {str(m.movie_id): m for m in movies}

    def recommend(self, target_user: User) -> Dict[str, float]:
        target_id_str = str(target_user.id)
        watched_set: Set[str] = {str(m) for m in target_user.watched_movies}
        user_communities: Set[str] = {str(c) for c in target_user.joined_communities}

        if not user_communities:
            return {}

        # Find community peers
        peer_movies: Counter[str] = Counter()
        for u in self.users:
            if str(u.id) == target_id_str:
                continue
            u_communities: Set[str] = {str(c) for c in u.joined_communities}
            if user_communities.intersection(u_communities):
                for m_id in u.watched_movies:
                    m_str = str(m_id)
                    if m_str not in watched_set and m_str in self.movies_by_id:
                        peer_movies[m_str] += 1

        scores: Dict[str, float] = {}
        for m_id, count in peer_movies.items():
            scores[m_id] = min(50.0, float(count) * 10.0)

        return scores
