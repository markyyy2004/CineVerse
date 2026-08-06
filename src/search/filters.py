"""Filtering rules and predicate builders for CineVerse search entities."""

from dataclasses import dataclass
from typing import List, Optional, Union, Any
from src.models.movie import Movie
from src.models.user import User
from src.models.actor import Actor
from src.models.director import Director
from src.models.community import Community


@dataclass
class MovieFilter:
    """Filter parameters for movie search queries."""

    genre_id: Optional[str] = None
    min_year: Optional[int] = None
    max_year: Optional[int] = None
    min_rating: Optional[float] = None
    max_rating: Optional[float] = None
    language_id: Optional[str] = None
    country_id: Optional[str] = None
    streaming_platform_id: Optional[str] = None
    min_runtime: Optional[int] = None
    max_runtime: Optional[int] = None

    def apply(self, movies: List[Movie]) -> List[Movie]:
        """Applies filters to a list of Movie objects."""
        filtered = movies
        if self.genre_id:
            g_target = str(self.genre_id).lower()
            filtered = [m for m in filtered if any(str(g).lower() == g_target for g in m.genre_ids)]
        if self.min_year is not None:
            filtered = [m for m in filtered if m.release_year >= self.min_year]
        if self.max_year is not None:
            filtered = [m for m in filtered if m.release_year <= self.max_year]
        if self.min_rating is not None:
            filtered = [m for m in filtered if m.average_rating >= self.min_rating]
        if self.max_rating is not None:
            filtered = [m for m in filtered if m.average_rating <= self.max_rating]
        if self.language_id:
            lang_target = str(self.language_id).lower()
            filtered = [m for m in filtered if str(m.language_id).lower() == lang_target]
        if self.country_id:
            c_target = str(self.country_id).lower()
            filtered = [m for m in filtered if str(m.country_id).lower() == c_target]
        if self.streaming_platform_id:
            plat_target = str(self.streaming_platform_id).lower()
            filtered = [m for m in filtered if any(str(p).lower() == plat_target for p in m.streaming_platform_ids)]
        if self.min_runtime is not None:
            filtered = [m for m in filtered if m.duration_minutes >= self.min_runtime]
        if self.max_runtime is not None:
            filtered = [m for m in filtered if m.duration_minutes <= self.max_runtime]
        return filtered


@dataclass
class UserFilter:
    """Filter parameters for user search queries."""

    country: Optional[str] = None
    min_age: Optional[int] = None
    max_age: Optional[int] = None
    min_movies_watched: Optional[int] = None
    community_id: Optional[Union[str, int]] = None
    activity_level: Optional[str] = None

    def apply(self, users: List[User]) -> List[User]:
        """Applies filters to a list of User objects."""
        filtered = users
        if self.country:
            c_target = str(self.country).lower()
            filtered = [u for u in filtered if str(u.country).lower() == c_target]
        if self.min_age is not None:
            filtered = [u for u in filtered if u.age >= self.min_age]
        if self.max_age is not None:
            filtered = [u for u in filtered if u.age <= self.max_age]
        if self.min_movies_watched is not None:
            filtered = [u for u in filtered if len(u.watched_movies) >= self.min_movies_watched]
        if self.community_id is not None:
            comm_target = str(self.community_id)
            filtered = [u for u in filtered if any(str(c) == comm_target for c in u.joined_communities)]
        if self.activity_level:
            act_target = self.activity_level.lower()
            filtered = [u for u in filtered if u.activity_level.lower() == act_target]
        return filtered


@dataclass
class PersonFilter:
    """Filter parameters for actor and director search queries."""

    nationality: Optional[str] = None
    min_birth_year: Optional[int] = None
    max_birth_year: Optional[int] = None

    def apply_actor(self, actors: List[Actor]) -> List[Actor]:
        """Applies filters to Actor list."""
        filtered = actors
        if self.nationality:
            n_target = self.nationality.lower()
            filtered = [a for a in filtered if a.nationality.lower() == n_target]
        if self.min_birth_year is not None:
            filtered = [a for a in filtered if a.birth_year >= self.min_birth_year]
        if self.max_birth_year is not None:
            filtered = [a for a in filtered if a.birth_year <= self.max_birth_year]
        return filtered

    def apply_director(self, directors: List[Director]) -> List[Director]:
        """Applies filters to Director list."""
        filtered = directors
        if self.nationality:
            n_target = self.nationality.lower()
            filtered = [d for d in filtered if d.nationality.lower() == n_target]
        if self.min_birth_year is not None:
            filtered = [d for d in filtered if d.birth_year >= self.min_birth_year]
        if self.max_birth_year is not None:
            filtered = [d for d in filtered if d.birth_year <= self.max_birth_year]
        return filtered


@dataclass
class CommunityFilter:
    """Filter parameters for community search queries."""

    topic_genre_id: Optional[str] = None
    min_members: Optional[int] = None

    def apply(self, communities: List[Community]) -> List[Community]:
        """Applies filters to Community list."""
        filtered = communities
        if self.topic_genre_id:
            g_target = str(self.topic_genre_id).lower()
            filtered = [c for c in filtered if c.topic_genre_id and str(c.topic_genre_id).lower() == g_target]
        if self.min_members is not None:
            filtered = [c for c in filtered if c.member_count >= self.min_members]
        return filtered
