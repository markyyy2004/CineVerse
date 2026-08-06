"""Community Recommendation Engine providing explainable recommendations."""

from dataclasses import dataclass, field
from typing import List, Dict, Any, Optional
from src.models.user import User
from src.models.community import Community
from src.community.community_similarity import CommunitySimilarityCalculator, CommunitySimilarityBreakdown
from src.community.community_scoring import CommunityScoringEngine, CommunityScoringWeights
from src.community.community_ranking import CommunityRankingEngine


@dataclass
class CommunityRecommendation:
    """Represents a personalized community recommendation result."""

    community: Community
    score: float
    reasons: List[str] = field(default_factory=list)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "community_id": str(self.community.community_id),
            "name": self.community.name,
            "category": self.community.category,
            "member_count": self.community.member_count,
            "score": self.score,
            "reasons": self.reasons,
        }


class CommunityRecommendationEngine:
    """Generates personalized community recommendations for CineVerse users."""

    def __init__(self, weights: Optional[CommunityScoringWeights] = None):
        self.scoring_engine = CommunityScoringEngine(weights)

    def generate_reasons(self, breakdown: CommunitySimilarityBreakdown) -> List[str]:
        reasons = []

        g_count = len(breakdown.shared_genres)
        if g_count > 0:
            reasons.append(f"{g_count} shared genre interest{'s' if g_count > 1 else ''}")

        a_count = len(breakdown.shared_actors)
        if a_count > 0:
            reasons.append(f"Features favorite actor{'s' if a_count > 1 else ''}")

        d_count = len(breakdown.shared_directors)
        if d_count > 0:
            reasons.append(f"Features favorite director{'s' if d_count > 1 else ''}")

        f_count = len(breakdown.friend_members)
        if f_count > 0:
            reasons.append(f"{f_count} friend{'s' if f_count > 1 else ''} joined")

        if not reasons:
            reasons.append("Popular community in your preferred category")

        return reasons

    def recommend(
        self,
        target_user: User,
        all_communities: List[Community],
        limit: int = 5,
    ) -> List[CommunityRecommendation]:
        joined_set = {str(c) for c in target_user.joined_communities}

        candidates = [c for c in all_communities if str(c.community_id) not in joined_set]
        if not candidates:
            return []

        scored_candidates = []
        for comm in candidates:
            breakdown = CommunitySimilarityCalculator.calculate_similarity(target_user, comm)
            score = self.scoring_engine.calculate_score(breakdown)
            reasons = self.generate_reasons(breakdown)
            scored_candidates.append((comm, score, reasons))

        ranked = CommunityRankingEngine.rank_candidates(scored_candidates)

        return [
            CommunityRecommendation(community=comm, score=score, reasons=reasons)
            for comm, score, reasons in ranked[:limit]
        ]
