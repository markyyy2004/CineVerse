"""Community similarity calculator evaluating target user preferences against community profiles."""

from dataclasses import dataclass
from typing import Set, Dict, Any
from src.models.user import User
from src.models.community import Community


@dataclass
class CommunitySimilarityBreakdown:
    """Dataclass holding similarity feature overlaps between a user and a community."""

    shared_genres: Set[str]
    shared_actors: Set[str]
    shared_directors: Set[str]
    shared_movies: Set[str]
    friend_members: Set[str]
    same_country: bool
    same_language: bool

    def to_dict(self) -> Dict[str, Any]:
        return {
            "shared_genres_count": len(self.shared_genres),
            "shared_actors_count": len(self.shared_actors),
            "shared_directors_count": len(self.shared_directors),
            "shared_movies_count": len(self.shared_movies),
            "friend_members_count": len(self.friend_members),
            "same_country": self.same_country,
            "same_language": self.same_language,
        }


class CommunitySimilarityCalculator:
    """Evaluates multi-dimensional similarity between a User and a Community."""

    @staticmethod
    def calculate_similarity(user: User, community: Community) -> CommunitySimilarityBreakdown:
        # User sets
        u_genres = {str(g).strip().lower() for g in user.favorite_genres}
        u_actors = {str(a).strip().lower() for a in user.favorite_actors}
        u_directors = {str(d).strip().lower() for d in user.favorite_directors}
        u_movies = {str(m) for m in user.watched_movies}
        u_friends = {str(f) for f in user.friends}

        # Community sets
        c_genres = {str(g).strip().lower() for g in community.genres}
        if community.topic_genre_id:
            c_genres.add(str(community.topic_genre_id).strip().lower())

        c_actors = {str(a).strip().lower() for a in community.favorite_actors}
        c_directors = {str(d).strip().lower() for d in community.favorite_directors}
        c_movies = {str(m) for m in community.favorite_movies}
        c_members = {str(m) for m in community.members}

        # Overlaps
        shared_genres = u_genres.intersection(c_genres)
        shared_actors = u_actors.intersection(c_actors)
        shared_directors = u_directors.intersection(c_directors)
        shared_movies = u_movies.intersection(c_movies)
        friend_members = u_friends.intersection(c_members)

        return CommunitySimilarityBreakdown(
            shared_genres=shared_genres,
            shared_actors=shared_actors,
            shared_directors=shared_directors,
            shared_movies=shared_movies,
            friend_members=friend_members,
            same_country=False,  # default placeholder
            same_language=False,
        )
