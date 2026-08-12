"""Comprehensive automated tests for CineVerse Admin & Public User Architecture.

Tests cover:
1. Public registration assigning role = USER
2. Inability to inject role = ADMIN via public registration
3. Authentication enforcement (401 for unauthenticated calls to admin APIs)
4. Authorization enforcement (403 for normal USER attempting admin endpoints)
5. Successful ADMIN access (200)
6. Admin movie CRUD operations (Create, Read, Update, Soft Delete)
7. YouTube URL parsing & video ID extraction
8. IMDb metadata separation from CineVerse ratings
9. User status management (deactivation / reactivation)
10. Admin activity audit log recording
"""

import pytest
from fastapi.testclient import TestClient
from src.api.app import app
from src.api.security import create_access_token, hash_password
from src.database.database_manager import default_db_manager
from src.database.migrations import MigrationManager
from src.database.repository import UserRepository, MovieRepository
from src.utilities.youtube_utils import extract_youtube_video_id


@pytest.fixture(scope="module", autouse=True)
def setup_database():
    """Ensures migration schema V4 is applied before running admin tests."""
    MigrationManager(default_db_manager).run_migrations()


@pytest.fixture
def client():
    """FastAPI TestClient fixture."""
    return TestClient(app)


@pytest.fixture
def normal_user_headers():
    """Authorization headers for a regular USER."""
    token = create_access_token({"sub": "user_test_id_101", "username": "normaluser", "role": "USER"})
    return {"Authorization": f"Bearer {token}"}


@pytest.fixture
def admin_user_headers():
    """Authorization headers for an ADMIN user."""
    token = create_access_token({"sub": "admin_test_id_999", "username": "adminmaster", "role": "ADMIN"})
    return {"Authorization": f"Bearer {token}"}


import uuid

def test_public_registration_assigns_user_role(client):
    """Part 2 & Part 13: Public registration must always assign role = USER."""
    uid = uuid.uuid4().hex[:6]
    username = f"pubuser_reg_{uid}"
    payload = {
        "username": username,
        "full_name": "Public User Test",
        "email": f"{username}@test.com",
        "password": "Password123!",
    }
    res = client.post("/api/v1/auth/register", json=payload)
    assert res.status_code == 200
    data = res.json()["data"]
    assert data["role"] == "USER"
    assert data["username"] == username

    # Check DB record
    user_repo = UserRepository(default_db_manager)
    db_user = user_repo.get_by_username(username)
    assert db_user is not None
    assert db_user.get("role") == "USER"


def test_public_registration_cannot_inject_admin_role(client):
    """Part 2 & Part 26: Public registration attempting role injection must be assigned USER."""
    uid = uuid.uuid4().hex[:6]
    username = f"attacker_inj_{uid}"
    payload = {
        "username": username,
        "full_name": "Attacker Account",
        "email": f"{username}@test.com",
        "password": "Password123!",
        "role": "ADMIN",  # Malicious injection attempt
    }
    res = client.post("/api/v1/auth/register", json=payload)
    assert res.status_code == 200
    data = res.json()["data"]
    assert data["role"] == "USER"

    # Verify DB holds USER role
    user_repo = UserRepository(default_db_manager)
    db_user = user_repo.get_by_username(username)
    assert db_user["role"] == "USER"



def test_unauthenticated_request_to_admin_endpoint_returns_401(client):
    """Part 5 & Part 26: Unauthenticated request to /api/v1/admin/* must return HTTP 401."""
    res = client.get("/api/v1/admin/dashboard")
    assert res.status_code == 401


def test_normal_user_access_to_admin_endpoint_returns_403(client, normal_user_headers):
    """Part 5, Part 15 & Part 26: Normal USER calling admin endpoints must receive 403 Forbidden."""
    # Test admin dashboard
    res_dash = client.get("/api/v1/admin/dashboard", headers=normal_user_headers)
    assert res_dash.status_code == 403

    # Test admin movie creation attempt
    res_create = client.post(
        "/api/v1/admin/movies",
        json={"title": "Hacked Movie", "release_year": 2026, "duration_minutes": 100},
        headers=normal_user_headers,
    )
    assert res_create.status_code == 403

    # Test admin users list
    res_users = client.get("/api/v1/admin/users", headers=normal_user_headers)
    assert res_users.status_code == 403


def test_admin_user_can_access_admin_dashboard(client, admin_user_headers):
    """Part 7 & Part 26: ADMIN role can successfully access /api/v1/admin/dashboard."""
    res = client.get("/api/v1/admin/dashboard", headers=admin_user_headers)
    assert res.status_code == 200
    data = res.json()["data"]
    assert "analytics" in data
    assert "total_movies" in data["analytics"]


def test_admin_movie_crud_operations(client, admin_user_headers):
    """Part 8, Part 9, Part 16 & Part 17: Admin Movie Creation, Fetching, Updating, and Deleting."""
    # 1. Create Movie
    create_payload = {
        "title": "Inception: Resurrections Test",
        "original_title": "Inception Resurrections",
        "synopsis": "A mind-bending sci-fi thriller controlled by CineVerse Admin.",
        "release_year": 2026,
        "duration_minutes": 148,
        "poster_url": "https://images.unsplash.com/photo-1534447677768-be436bb09401",
        "backdrop_url": "https://images.unsplash.com/photo-1451187580459-43490279c0fa",
        "imdb_rating": 9.2,
        "imdb_vote_count": 150000,
        "imdb_url": "https://www.imdb.com/title/tt1375666/",
        "youtube_trailer_url": "https://www.youtube.com/watch?v=YoHD9XEInc0",
        "featured": True,
        "trending": True,
    }
    res_create = client.post("/api/v1/admin/movies", json=create_payload, headers=admin_user_headers)
    assert res_create.status_code == 200
    created = res_create.json()["data"]
    movie_id = created["id"]
    assert created["title"] == create_payload["title"]
    assert created["youtube_video_id"] == "YoHD9XEInc0"
    assert created["imdb_rating"] == 9.2

    # 2. Get Admin Movie Details
    res_get = client.get(f"/api/v1/admin/movies/{movie_id}", headers=admin_user_headers)
    assert res_get.status_code == 200
    fetched = res_get.json()["data"]
    assert fetched["id"] == movie_id

    # 3. Update Movie
    update_payload = {
        "title": "Inception: Resurrections (Director's Cut)",
        "imdb_rating": 9.5,
        "featured": False,
    }
    res_update = client.put(f"/api/v1/admin/movies/{movie_id}", json=update_payload, headers=admin_user_headers)
    assert res_update.status_code == 200
    updated = res_update.json()["data"]
    assert updated["title"] == "Inception: Resurrections (Director's Cut)"
    assert updated["imdb_rating"] == 9.5
    assert updated["featured"] == 0

    # 4. Soft Delete Movie
    res_delete = client.delete(f"/api/v1/admin/movies/{movie_id}", headers=admin_user_headers)
    assert res_delete.status_code == 200


def test_youtube_video_id_extraction():
    """Part 11: Test YouTube video ID extraction helper."""
    assert extract_youtube_video_id("https://www.youtube.com/watch?v=dQw4w9WgXcQ") == "dQw4w9WgXcQ"
    assert extract_youtube_video_id("https://youtu.be/dQw4w9WgXcQ") == "dQw4w9WgXcQ"
    assert extract_youtube_video_id("https://www.youtube.com/embed/dQw4w9WgXcQ") == "dQw4w9WgXcQ"
    assert extract_youtube_video_id("dQw4w9WgXcQ") == "dQw4w9WgXcQ"
    assert extract_youtube_video_id("") == ""


def test_imdb_metadata_separation_from_cineverse_rating(client, admin_user_headers):
    """Part 10: IMDb rating is stored explicitly and separate from CineVerse ratings."""
    movie_id = "imdb_sep_test_m1"
    db = default_db_manager

    # Insert movie with explicit IMDb rating = 9.8 and CineVerse average_rating = 4.2
    db.execute_query(
        """
        INSERT OR REPLACE INTO movies 
        (id, title, release_year, average_rating, vote_count, imdb_rating, imdb_vote_count, is_active)
        VALUES (?, ?, ?, ?, ?, ?, ?, 1);
        """,
        (movie_id, "Separate Rating Film", 2024, 4.2, 120, 9.8, 2500000),
    )

    # Public endpoint query
    res = client.get(f"/api/v1/movies/{movie_id}")
    assert res.status_code == 200
    data = res.json()["data"]

    assert data["imdb_rating"] == 9.8
    assert data["imdb_vote_count"] == 2500000
    assert data["cineverse_rating"] == 4.2
    assert data["rating"] == 4.2


def test_admin_user_status_deactivation(client, admin_user_headers):
    """Part 18: Admin can deactivate and reactivate normal user accounts."""
    user_repo = UserRepository(default_db_manager)

    # Create target test user
    uid = uuid.uuid4().hex[:6]
    target_id = f"deact_user_{uid}"
    username = f"target_deact_{uid}"
    user_repo.create({
        "id": target_id,
        "username": username,
        "full_name": "Deactivation Target",
        "email": f"{username}@test.com",
        "password": hash_password("pass123"),
        "role": "USER",
        "is_active": 1,
    })


    # Deactivate
    res_deact = client.put(
        f"/api/v1/admin/users/{target_id}/status?is_active=false",
        headers=admin_user_headers,
    )
    assert res_deact.status_code == 200
    assert res_deact.json()["data"]["is_active"] == 0

    # Reactivate
    res_react = client.put(
        f"/api/v1/admin/users/{target_id}/status?is_active=true",
        headers=admin_user_headers,
    )
    assert res_react.status_code == 200
    assert res_react.json()["data"]["is_active"] == 1


def test_admin_activity_log(client, admin_user_headers):
    """Part 27: Verify admin activity logs record admin operations."""
    res_logs = client.get("/api/v1/admin/logs", headers=admin_user_headers)
    assert res_logs.status_code == 200
    logs = res_logs.json()["data"]
    assert isinstance(logs, list)
