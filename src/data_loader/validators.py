"""Validation engine for dataset records, schemas, and integrity rules."""

from typing import Any, Dict, List, Optional, Set
from src.data_loader.exceptions import (
    DuplicateIDError,
    InvalidReferenceError,
    ValidationError,
)
from src.data_loader.logger import logger


class DatasetValidator:
    """Provides validation routines for CineVerse dataset entities."""

    @staticmethod
    def validate_required_keys(
        record: Dict[str, Any], required_keys: List[str], entity_name: str
    ) -> None:
        """Ensures a record contains all mandatory schema keys.

        Args:
            record: Dictionary record to inspect.
            required_keys: List of expected key names.
            entity_name: Entity label for error reporting.

        Raises:
            ValidationError: If any required key is missing.
        """
        for key in required_keys:
            if key not in record:
                msg = f"Validation failure: missing required field '{key}' in {entity_name} record."
                logger.error(msg)
                raise ValidationError(msg)

    @staticmethod
    def validate_unique_ids(
        records: List[Dict[str, Any]], id_field: str = "id", entity_name: str = "Entity"
    ) -> Set[Any]:
        """Validates that all records contain unique IDs.

        Args:
            records: List of entity dictionaries.
            id_field: Primary key field name (e.g., 'id', 'user_id', 'movie_id').
            entity_name: Entity label for error reporting.

        Returns:
            Set of extracted unique IDs.

        Raises:
            DuplicateIDError: If a duplicate ID is encountered.
            ValidationError: If an ID field is missing or None.
        """
        seen_ids: Set[Any] = set()
        for idx, rec in enumerate(records):
            val = rec.get(id_field)
            if val is None:
                msg = f"Validation failure: missing '{id_field}' field in {entity_name} at index {idx}."
                logger.error(msg)
                raise ValidationError(msg)
            if val in seen_ids:
                msg = f"Duplicate ID Error: duplicate '{id_field}' value '{val}' in {entity_name} dataset."
                logger.warning(msg)
                raise DuplicateIDError(msg)
            seen_ids.add(val)
        return seen_ids

    @staticmethod
    def validate_users(
        users: List[Dict[str, Any]],
        reference_data: Optional[Dict[str, Set[Any]]] = None,
    ) -> None:
        """Validates User dataset records and foreign key constraints.

        Args:
            users: List of user dictionary records.
            reference_data: Optional dict mapping entity keys to sets of valid IDs.

        Raises:
            ValidationError, DuplicateIDError, InvalidReferenceError.
        """
        logger.info(f"Validating {len(users)} User records...")
        required_keys = ["id", "username", "full_name", "age"]
        user_ids = DatasetValidator.validate_unique_ids(users, "id", "User")

        for user in users:
            DatasetValidator.validate_required_keys(user, required_keys, "User")
            
            # Name and username non-empty
            if not str(user["username"]).strip() or not str(user["full_name"]).strip():
                raise ValidationError(f"Invalid User: empty username or full_name for user ID {user['id']}")

            # Age bounds check (13 to 100)
            age = user["age"]
            if not isinstance(age, (int, float)) or not (13 <= age <= 100):
                raise ValidationError(f"Invalid User age '{age}' for user ID {user['id']}. Must be 13-100.")

            # Validate reference IDs if provided
            if reference_data:
                valid_communities = reference_data.get("communities", set())
                if valid_communities:
                    for c_id in user.get("joined_communities", []):
                        if c_id not in valid_communities:
                            raise InvalidReferenceError(
                                f"Invalid Community reference '{c_id}' in user ID {user['id']}"
                            )

                valid_movies = reference_data.get("movies", set())
                if valid_movies:
                    for m_id in user.get("watched_movies", []) + user.get("watchlist", []):
                        if m_id not in valid_movies:
                            raise InvalidReferenceError(
                                f"Invalid Movie reference '{m_id}' in user ID {user['id']}"
                            )

        logger.info("User dataset validation completed successfully.")

    @staticmethod
    def validate_movies(
        movies: List[Dict[str, Any]],
        reference_data: Optional[Dict[str, Set[Any]]] = None,
    ) -> None:
        """Validates Movie dataset records.

        Args:
            movies: List of movie dictionary records.
            reference_data: Optional dict mapping entity keys to sets of valid IDs.
        """
        logger.info(f"Validating {len(movies)} Movie records...")
        required_keys = ["id", "title", "director_id", "actor_ids", "genre_ids"]
        DatasetValidator.validate_unique_ids(movies, "id", "Movie")

        for movie in movies:
            DatasetValidator.validate_required_keys(movie, required_keys, "Movie")

            if not str(movie["title"]).strip():
                raise ValidationError(f"Invalid Movie: empty title for movie ID {movie['id']}")

            runtime = movie.get("runtime", movie.get("duration_minutes", 100))
            if runtime <= 0:
                raise ValidationError(f"Invalid Movie runtime '{runtime}' for movie ID {movie['id']}")

            rating = movie.get("imdb_rating", movie.get("average_rating", 5.0))
            if not (0.0 <= rating <= 10.0):
                raise ValidationError(f"Invalid Movie rating '{rating}' for movie ID {movie['id']}")

            if reference_data:
                valid_directors = reference_data.get("directors", set())
                if valid_directors and movie["director_id"] not in valid_directors:
                    raise InvalidReferenceError(
                        f"Invalid Director reference '{movie['director_id']}' in movie ID {movie['id']}"
                    )

                valid_actors = reference_data.get("actors", set())
                if valid_actors:
                    for a_id in movie["actor_ids"]:
                        if a_id not in valid_actors:
                            raise InvalidReferenceError(
                                f"Invalid Actor reference '{a_id}' in movie ID {movie['id']}"
                            )

        logger.info("Movie dataset validation completed successfully.")

    @staticmethod
    def validate_actors(
        actors: List[Dict[str, Any]],
        reference_data: Optional[Dict[str, Set[Any]]] = None,
    ) -> None:
        """Validates Actor records."""
        logger.info(f"Validating {len(actors)} Actor records...")
        DatasetValidator.validate_unique_ids(actors, "id", "Actor")

        for actor in actors:
            name = actor.get("name")
            if not name or not str(name).strip():
                raise ValidationError(f"Invalid Actor: empty name for actor ID {actor.get('id')}")

            if reference_data:
                valid_movies = reference_data.get("movies", set())
                if valid_movies:
                    for m_id in actor.get("movie_ids", []):
                        if m_id not in valid_movies:
                            raise InvalidReferenceError(
                                f"Invalid Movie reference '{m_id}' in actor ID {actor['id']}"
                            )

        logger.info("Actor dataset validation completed successfully.")

    @staticmethod
    def validate_directors(
        directors: List[Dict[str, Any]],
        reference_data: Optional[Dict[str, Set[Any]]] = None,
    ) -> None:
        """Validates Director records."""
        logger.info(f"Validating {len(directors)} Director records...")
        DatasetValidator.validate_unique_ids(directors, "id", "Director")

        for director in directors:
            name = director.get("name")
            if not name or not str(name).strip():
                raise ValidationError(f"Invalid Director: empty name for director ID {director.get('id')}")

            if reference_data:
                valid_movies = reference_data.get("movies", set())
                if valid_movies:
                    for m_id in director.get("movie_ids", []):
                        if m_id not in valid_movies:
                            raise InvalidReferenceError(
                                f"Invalid Movie reference '{m_id}' in director ID {director['id']}"
                            )

        logger.info("Director dataset validation completed successfully.")

    @staticmethod
    def validate_communities(communities: List[Dict[str, Any]]) -> None:
        """Validates Community records."""
        logger.info(f"Validating {len(communities)} Community records...")
        DatasetValidator.validate_unique_ids(communities, "id", "Community")

        for community in communities:
            if not str(community.get("name", "")).strip():
                raise ValidationError(f"Invalid Community: empty name for community ID {community.get('id')}")
            if community.get("member_count", 0) < 0:
                raise ValidationError(
                    f"Invalid Community member_count < 0 for community ID {community.get('id')}"
                )

        logger.info("Community dataset validation completed successfully.")

    @staticmethod
    def validate_ratings(ratings: List[Dict[str, Any]]) -> None:
        """Validates Rating records."""
        logger.info(f"Validating {len(ratings)} Rating records...")
        seen_pairs: Set[tuple] = set()

        for rating in ratings:
            score = rating.get("rating", rating.get("score"))
            if score is None or not (1.0 <= float(score) <= 5.0):
                raise ValidationError(f"Invalid Rating score '{score}'. Must be between 1.0 and 5.0.")

            u_id = rating.get("user_id")
            m_id = rating.get("movie_id")
            pair = (u_id, m_id)

            if pair in seen_pairs:
                raise DuplicateIDError(f"Duplicate rating entry for user '{u_id}' and movie '{m_id}'.")
            seen_pairs.add(pair)

        logger.info("Rating dataset validation completed successfully.")

    @staticmethod
    def validate_reviews(reviews: List[Dict[str, Any]]) -> None:
        """Validates Review records."""
        logger.info(f"Validating {len(reviews)} Review records...")
        DatasetValidator.validate_unique_ids(reviews, "id", "Review")

        for review in reviews:
            text = review.get("review", review.get("review_text", ""))
            if not str(text).strip():
                raise ValidationError(f"Invalid Review: empty review text for review ID {review.get('id')}")

        logger.info("Review dataset validation completed successfully.")

    @staticmethod
    def validate_friendships(friendships: List[Dict[str, Any]]) -> None:
        """Validates Friendship records."""
        logger.info(f"Validating {len(friendships)} Friendship records...")
        seen_pairs: Set[tuple] = set()

        for friendship in friendships:
            u1 = friendship.get("user_id", friendship.get("user_id_1"))
            u2 = friendship.get("friend_id", friendship.get("user_id_2"))

            if u1 == u2:
                raise ValidationError(f"Invalid self-friendship for user ID '{u1}'.")

            pair = (u1, u2)
            if pair in seen_pairs:
                raise DuplicateIDError(f"Duplicate friendship record for pair {pair}.")
            seen_pairs.add(pair)

        logger.info("Friendship dataset validation completed successfully.")

    @staticmethod
    def validate_watchlists(watchlists: List[Dict[str, Any]]) -> None:
        """Validates Watchlist records."""
        logger.info(f"Validating {len(watchlists)} Watchlist records...")
        seen_pairs: Set[tuple] = set()

        for w in watchlists:
            u_id = w.get("user_id")
            m_id = w.get("movie_id")
            if u_id and m_id:
                pair = (u_id, m_id)
                if pair in seen_pairs:
                    raise DuplicateIDError(f"Duplicate watchlist entry for user '{u_id}' and movie '{m_id}'.")
                seen_pairs.add(pair)

        logger.info("Watchlist dataset validation completed successfully.")
