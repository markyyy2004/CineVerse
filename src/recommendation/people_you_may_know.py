"""People You May Know recommendation engine with explainable reason generation."""

from dataclasses import dataclass, field
from typing import List, Dict, Any, Optional
from src.models.user import User
from src.recommendation.similarity_engine import SimilarityEngine, SimilarityBreakdown
from src.recommendation.scoring import ScoringEngine, ScoringWeights
from src.recommendation.ranking import RecommendationRankingEngine


@dataclass
class FriendRecommendation:
    """Represents a personalized friend recommendation with score and explanations."""

    candidate: User
    score: float
    reasons: List[str] = field(default_factory=list)
    breakdown: Dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        """Converts friend recommendation to dictionary representation."""
        return {
            "candidate_id": str(self.candidate.id),
            "username": self.candidate.username,
            "full_name": self.candidate.full_name,
            "score": self.score,
            "reasons": self.reasons,
            "breakdown": self.breakdown,
        }


class PeopleYouMayKnowEngine:
    """Generates explainable People You May Know recommendations for users."""

    def __init__(self, scoring_weights: Optional[ScoringWeights] = None):
        """Initializes PYMK engine with scoring weights."""
        self.scoring_engine = ScoringEngine(scoring_weights)

    def filter_candidates(self, target_user: User, all_users: List[User]) -> List[User]:
        """Filters candidates to exclude target user, existing friends, and inactive users."""
        target_id_str = str(target_user.id)
        existing_friends = {str(f) for f in target_user.friends}

        candidates = []
        for user in all_users:
            u_id_str = str(user.id)
            if u_id_str == target_id_str:
                continue
            if u_id_str in existing_friends:
                continue
            if hasattr(user, "is_active") and not getattr(user, "is_active"):
                continue
            candidates.append(user)

        return candidates

    def generate_reasons(self, breakdown: SimilarityBreakdown) -> List[str]:
        """Generates human-readable explanation strings for recommendations."""
        reasons = []

        # Mutual friends
        m_count = len(breakdown.mutual_friends)
        if m_count == 1:
            reasons.append("1 mutual friend")
        elif m_count > 1:
            reasons.append(f"{m_count} mutual friends")

        # Shared genres
        g_count = len(breakdown.shared_genres)
        if g_count == 1:
            reasons.append(f"Shares favorite genre ({list(breakdown.shared_genres)[0].title()})")
        elif g_count > 1:
            reasons.append(f"{g_count} shared favorite genres")

        # Shared actors
        a_count = len(breakdown.shared_actors)
        if a_count > 0:
            reasons.append(f"{a_count} shared favorite actor{'s' if a_count > 1 else ''}")

        # Shared directors
        d_count = len(breakdown.shared_directors)
        if d_count > 0:
            reasons.append(f"{d_count} shared favorite director{'s' if d_count > 1 else ''}")

        # Shared movies
        mov_count = len(breakdown.shared_movies)
        if mov_count > 0:
            reasons.append(f"{mov_count} common movie{'s' if mov_count > 1 else ''} watched")

        # Shared communities
        c_count = len(breakdown.shared_communities)
        if c_count > 0:
            reasons.append(f"{c_count} shared community membership{'s' if c_count > 1 else ''}")

        # Country & Language
        if breakdown.same_country:
            reasons.append("Same country")
        if breakdown.same_language:
            reasons.append("Same language")

        return reasons

    def recommend(
        self,
        target_user: User,
        all_users: List[User],
        limit: int = 10,
    ) -> List[FriendRecommendation]:
        """Generates top N friend recommendations for target user."""
        candidates = self.filter_candidates(target_user, all_users)
        if not candidates:
            return []

        scored_list = []
        for candidate in candidates:
            breakdown = SimilarityEngine.calculate_similarity(target_user, candidate)
            score = self.scoring_engine.calculate_score(breakdown)
            if score > 0:
                reasons = self.generate_reasons(breakdown)
                scored_list.append((candidate, score, breakdown, reasons))

        # Rank candidates deterministically
        ranked = RecommendationRankingEngine.rank_candidates(scored_list)

        results = []
        for candidate, score, breakdown, reasons in ranked[:limit]:
            rec = FriendRecommendation(
                candidate=candidate,
                score=score,
                reasons=reasons,
                breakdown=breakdown.to_dict(),
            )
            results.append(rec)

        return results
