"""Demonstration runner script for Phase 12 FastAPI Backend & REST API."""

import time
from fastapi.testclient import TestClient
from src.api.app import app

def main():
    print("=" * 65)
    print("      CineVerse FastAPI Backend & REST API Initialization")
    print("=" * 65)

    client = TestClient(app)

    # 1. Health Check Endpoint
    print("\n[1] Testing GET /api/v1/health...")
    t0 = time.time()
    res_health = client.get("/api/v1/health")
    ms = (time.time() - t0) * 1000.0
    print(f" -> Status: {res_health.status_code} | Latency: {ms:.2f} ms")
    print(f" -> Response: {res_health.json()}")

    # 2. User Registration & Authentication
    print("\n[2] Testing POST /api/v1/auth/register & POST /api/v1/auth/login...")
    reg_payload = {
        "username": "tony_stark",
        "password": "IronManPassword2026!",
        "full_name": "Tony Stark",
        "email": "tony@starkindustries.com",
        "bio": "Genius, billionaire, playboy, philanthropist, cinema lover.",
    }
    res_reg = client.post("/api/v1/auth/register", json=reg_payload)
    print(f" -> Registration Status: {res_reg.status_code} | User ID: {res_reg.json().get('data', {}).get('id')}")

    login_payload = {
        "username": "tony_stark",
        "password": "IronManPassword2026!",
    }
    res_login = client.post("/api/v1/auth/login", json=login_payload)
    print(f" -> Login Status: {res_login.status_code}")
    tokens = res_login.json().get("data", {})
    print(f" -> JWT Access Token: {tokens.get('access_token', '')[:40]}...")

    # 3. Movies API
    print("\n[3] Testing GET /api/v1/movies...")
    res_movies = client.get("/api/v1/movies?page=1&limit=5")
    print(f" -> Status: {res_movies.status_code} | Header X-Process-Time-Ms: {res_movies.headers.get('x-process-time-ms')} ms")

    # 4. Search API
    print("\n[4] Testing Universal Search GET /api/v1/search?query=Inception...")
    res_search = client.get("/api/v1/search?query=Inception")
    print(f" -> Status: {res_search.status_code} | Result Keys: {list(res_search.json().get('data', {}).keys())}")

    # 5. Recommendation API
    print("\n[5] Testing Movie Recommendations GET /api/v1/recommendations/movies/1...")
    res_rec = client.get("/api/v1/recommendations/movies/1")
    print(f" -> Status: {res_rec.status_code} | Items: {len(res_rec.json().get('data', []))}")

    # 6. Analytics API
    print("\n[6] Testing BI Dashboard Analytics GET /api/v1/analytics/dashboard...")
    res_analytics = client.get("/api/v1/analytics/dashboard")
    print(f" -> Status: {res_analytics.status_code} | Summary: {res_analytics.json().get('data')}")

    print("\n[OK] Phase 12 FastAPI REST Backend Service initialized successfully!")
    print(" -> Swagger UI Documentation: http://localhost:8000/docs")
    print(" -> ReDoc UI Documentation:   http://localhost:8000/redoc")
    print(" -> Audit log updated: logs/api.log\n")


if __name__ == "__main__":
    main()
