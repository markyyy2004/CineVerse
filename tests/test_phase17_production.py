"""Unit and Integration Test Suite for Phase 17 Production & Deployment features."""

import pytest
from fastapi.testclient import TestClient
from src.api.app import app
from src.utilities.redis_client import RedisClient, default_redis_client
from src.analytics.review_nlp import ReviewNLPService
from src.analytics.trend_detection import calculate_trending_score, TrendingWeights
from src.api.security import UserRole, check_role_permission

client = TestClient(app)


def test_root_health_check_endpoint():
    """Verifies GET /health endpoint returns healthy status and service versions."""
    response = client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] in ["healthy", "degraded"]
    assert "database" in data
    assert "redis" in data
    assert "model" in data
    assert data["version"] == "1.0.0"


def test_api_v1_health_check_endpoint():
    """Verifies GET /api/v1/health endpoint."""
    response = client.get("/api/v1/health")
    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True
    assert "status" in data["data"]


def test_redis_client_in_memory_fallback():
    """Verifies RedisClient set, get, and delete using in-memory fallback."""
    redis_test = RedisClient(host="invalid_host_for_test", port=9999)
    assert redis_test.is_connected is False
    
    redis_test.set("test_key", {"foo": "bar"}, ttl_seconds=60)
    cached = redis_test.get("test_key")
    assert cached == {"foo": "bar"}
    
    redis_test.delete("test_key")
    assert redis_test.get("test_key") is None


def test_recommendation_user_endpoint():
    """Verifies GET /api/v1/recommendations/{user_id} endpoint."""
    response = client.get("/api/v1/recommendations/u1")
    assert response.status_code == 200
    data = response.json()
    assert data["user_id"] == "u1"
    assert "recommendations" in data
    assert isinstance(data["recommendations"], list)
    if data["recommendations"]:
        first = data["recommendations"][0]
        assert "movie_id" in first
        assert "score" in first
        assert "reason" in first


def test_social_recommendations_endpoint():
    """Verifies GET /api/v1/recommendations/social/{user_id} endpoint."""
    response = client.get("/api/v1/recommendations/social/u1")
    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True
    res_data = data["data"]
    assert "movies" in res_data
    assert "people" in res_data
    assert "communities" in res_data


def test_review_nlp_service():
    """Verifies ReviewNLPService sentiment analysis and aspect detection."""
    nlp = ReviewNLPService()
    
    pos_res = nlp.analyze_single_review("The acting was great and visuals were stunning masterpiece!")
    assert pos_res["sentiment"] == "positive"
    assert "acting" in pos_res["aspects"]
    assert "visuals" in pos_res["aspects"]
    
    neg_res = nlp.analyze_single_review("Terrible boring plot with awful script.")
    assert neg_res["sentiment"] == "negative"
    assert "story" in neg_res["aspects"]

    reviews_mock = [
        {"review_text": "Great acting and amazing soundtrack!"},
        {"review_text": "Beautiful visuals and epic cinematography."},
    ]
    summary = nlp.analyze_movie_reviews(reviews_mock)
    assert summary["overall_sentiment_pct"] >= 50.0
    assert len(summary["most_discussed_aspects"]) > 0


def test_calculate_trending_score():
    """Verifies dynamic trending score formula and time decay."""
    score_high = calculate_trending_score(
        ratings_count=100,
        reviews_count=50,
        watchlist_additions=30,
        social_activity_count=20,
        recent_growth_pct=15.0,
        days_old=1,
    )
    
    score_old = calculate_trending_score(
        ratings_count=100,
        reviews_count=50,
        watchlist_additions=30,
        social_activity_count=20,
        recent_growth_pct=15.0,
        days_old=100,
    )
    
    assert score_high > score_old
    assert score_high > 0.0


def test_role_based_access_control():
    """Verifies role permission checks and hierarchy."""
    assert check_role_permission("ADMIN", UserRole.MODERATOR) is True
    assert check_role_permission("MODERATOR", UserRole.MODERATOR) is True
    assert check_role_permission("USER", UserRole.MODERATOR) is False


def test_moderation_system_endpoints():
    """Verifies report, block, mute, and moderation reports list endpoints."""
    # Submit report
    rep_res = client.post("/api/v1/moderation/report", json={
        "reporter_id": "u1",
        "entity_type": "review",
        "entity_id": "r100",
        "reason": "Spam and inappropriate language",
    })
    assert rep_res.status_code == 200
    assert rep_res.json()["data"]["status"] == "pending"

    # Block user
    block_res = client.post("/api/v1/moderation/block", json={
        "user_id": "u1",
        "target_id": "u2",
    })
    assert block_res.status_code == 200

    # Mute user
    mute_res = client.post("/api/v1/moderation/mute", json={
        "user_id": "u1",
        "target_id": "u3",
    })
    assert mute_res.status_code == 200

    # List reports as Moderator
    reports_res = client.get("/api/v1/moderation/reports?user_role=MODERATOR")
    assert reports_res.status_code == 200
    assert reports_res.json()["success"] is True

    # List reports as normal User (Forbidden)
    forbidden_res = client.get("/api/v1/moderation/reports?user_role=USER")
    assert forbidden_res.status_code == 403
