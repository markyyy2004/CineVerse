"""Unit tests for CineVerse data models."""

import unittest
from src.models.user import User
from src.models.movie import Movie
from src.models.actor import Actor
from src.models.director import Director
from src.models.community import Community
from src.models.review import Review
from src.models.rating import Rating
from src.models.watchlist import Watchlist


class TestModels(unittest.TestCase):
    """Test suite for data model dataclasses."""

    def test_user_model_serialization(self):
        """Test User model dictionary conversion."""
        user = User(
            user_id="USR-1001",
            username="cinemafan",
            email="fan@example.com",
            full_name="Cinema Fanatic",
            join_date="2026-01-01",
            favorite_genres=["GNR-001"],
        )
        user_dict = user.to_dict()
        self.assertEqual(user_dict["user_id"], "USR-1001")
        self.assertEqual(user_dict["username"], "cinemafan")

        deserialized_user = User.from_dict(user_dict)
        self.assertEqual(deserialized_user.user_id, user.user_id)
        self.assertEqual(deserialized_user.favorite_genres, ["GNR-001"])

    def test_movie_model_serialization(self):
        """Test Movie model dictionary conversion."""
        movie = Movie(
            movie_id="MOV-5001",
            title="Inception",
            release_year=2010,
            duration_minutes=148,
            synopsis="A thief who steals corporate secrets...",
            director_id="DIR-3001",
            average_rating=4.8,
        )
        movie_dict = movie.to_dict()
        self.assertEqual(movie_dict["title"], "Inception")

        deserialized_movie = Movie.from_dict(movie_dict)
        self.assertEqual(deserialized_movie.movie_id, "MOV-5001")
        self.assertEqual(deserialized_movie.release_year, 2010)
        self.assertEqual(deserialized_movie.average_rating, 4.8)

    def test_actor_and_director_models(self):
        """Test Actor and Director dataclasses."""
        actor = Actor(
            actor_id="ACT-2001",
            name="Leonardo DiCaprio",
            birth_year=1974,
            nationality="USA",
        )
        director = Director(
            director_id="DIR-3001",
            name="Christopher Nolan",
            birth_year=1970,
            nationality="UK",
        )
        self.assertEqual(actor.to_dict()["name"], "Leonardo DiCaprio")
        self.assertEqual(director.to_dict()["name"], "Christopher Nolan")

    def test_community_review_rating_watchlist(self):
        """Test Community, Review, Rating, and Watchlist dataclasses."""
        community = Community(
            community_id="COM-4001",
            name="Sci-Fi Buffs",
            description="For sci-fi lovers",
            creator_id="USR-1001",
        )
        review = Review(
            review_id="REV-9501",
            user_id="USR-1001",
            movie_id="MOV-5001",
            review_text="Masterpiece",
        )
        rating = Rating(
            rating_id="RTG-9001",
            user_id="USR-1001",
            movie_id="MOV-5001",
            score=5.0,
        )
        watchlist = Watchlist(
            watchlist_id="WTL-6001",
            user_id="USR-1001",
            movie_ids=["MOV-5001"],
        )

        self.assertEqual(community.to_dict()["name"], "Sci-Fi Buffs")
        self.assertEqual(review.to_dict()["review_text"], "Masterpiece")
        self.assertEqual(rating.to_dict()["score"], 5.0)
        self.assertEqual(watchlist.to_dict()["movie_ids"], ["MOV-5001"])


if __name__ == "__main__":
    unittest.main()

