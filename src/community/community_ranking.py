"""Deterministic ranking engine for community recommendations."""

from typing import List, Tuple
from src.models.community import Community


class CommunityRankingEngine:
    """Sorts community recommendations deterministically."""

    @staticmethod
    def rank_candidates(scored_candidates: List[Tuple[Community, float, List[str]]]) -> List[Tuple[Community, float, List[str]]]:
        """Ranks list of (Community, score, reasons) tuples.

        Sort order:
        1. Score (descending)
        2. Member count (descending)
        3. Community name (alphabetical)
        """
        def sort_key(item: Tuple[Community, float, List[str]]):
            comm: Community = item[0]
            score: float = item[1]
            return (
                -score,
                -comm.member_count,
                comm.name.lower(),
            )

        return sorted(scored_candidates, key=sort_key)
