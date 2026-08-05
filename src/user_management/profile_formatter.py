"""Profile formatter module for rendering clean CLI ASCII representations of User profiles."""

from src.models.user import User
from src.user_management.profile_statistics import ProfileStatistics


class ProfileFormatter:
    """Formats User objects into structured, human-readable CLI profile strings."""

    @staticmethod
    def format_profile_cli(user: User) -> str:
        """Renders a human-readable ASCII card summary of a User profile.

        Args:
            user: User object to format.

        Returns:
            Formatted multi-line ASCII string representation.
        """
        stats = ProfileStatistics.get_profile_statistics(user)
        genres_str = (
            ", ".join(str(g) for g in user.favorite_genres)
            if user.favorite_genres
            else "None listed"
        )
        actors_str = (
            ", ".join(str(a) for a in user.favorite_actors)
            if user.favorite_actors
            else "None listed"
        )
        directors_str = (
            ", ".join(str(d) for d in user.favorite_directors)
            if user.favorite_directors
            else "None listed"
        )
        communities_str = (
            ", ".join(str(c) for c in user.joined_communities)
            if user.joined_communities
            else "None joined"
        )

        lines = [
            "=" * 50,
            f"                 CINEVERSE PROFILE                ",
            "=" * 50,
            f" Name:          {user.full_name}",
            f" Handle:        @{user.username}",
            f" User ID:       {user.id}",
            f" Age:           {user.age}",
            f" Location:      {user.country} | Language: {user.language}",
            f" Activity Tier: {stats['activity_level']}",
            f" Social Score:  {stats['social_score']}",
            "-" * 50,
            f" Bio:",
            f" \"{user.bio}\"",
            "-" * 50,
            f" 🎬 Statistics:",
            f" - Movies Watched:     {stats['movies_watched']}",
            f" - Watchlist Items:    {stats['watchlist_size']}",
            f" - Friends Count:      {stats['friends_count']}",
            f" - Communities Joined: {stats['communities_count']}",
            f" - Reviews Written:    {stats['reviews_count']}",
            f" - Average Rating:     {stats['average_rating_given']} / 5.0",
            "-" * 50,
            f" 🌟 Favorites:",
            f" - Genres:    {genres_str}",
            f" - Actors:    {actors_str}",
            f" - Directors: {directors_str}",
            "-" * 50,
            f" 👥 Joined Communities:",
            f" - {communities_str}",
            "=" * 50,
        ]
        return "\n".join(lines)
