# CineVerse Dataset Schema & Specification

This document details the 16 dataset entities planned for CineVerse, including primary keys, attributes, and foreign key relationships.

---

## Entity Schema Summary

```
                      +-------------------+
                      |       Users       |
                      +-------------------+
                               |
       +-----------------------+-----------------------+
       |                       |                       |
       v                       v                       v
+---------------+       +---------------+       +---------------+
|  Friendships  |       |   Watchlists  |       |   Ratings     |
+---------------+       +---------------+       +---------------+
                                                       |
                                                       v
                                                +---------------+
                                                |    Reviews    |
                                                +---------------+
                                                       |
                                                       v
                                                +---------------+
                                                |    Movies     |
                                                +---------------+
                                                       |
       +-----------------------+-----------------------+-----------------------+
       |                       |                       |                       |
       v                       v                       v                       v
+---------------+       +---------------+       +---------------+       +---------------+
|    Actors     |       |   Directors   |       |    Genres     |       |    Studios    |
+---------------+       +---------------+       +---------------+       +---------------+
```

---

## Detailed Entity Schemas

### 1. Users (`users.json`)
* `user_id` (str): Unique identifier (e.g., `"USR-1001"`).
* `username` (str): User handle.
* `email` (str): Email address.
* `full_name` (str): Display name.
* `join_date` (str): ISO format date (`YYYY-MM-DD`).
* `favorite_genres` (List[str]): List of genre IDs/names.
* `favorite_actors` (List[str]): List of actor IDs.
* `favorite_directors` (List[str]): List of director IDs.
* `joined_communities` (List[str]): List of community IDs.

### 2. Movies (`movies.json`)
* `movie_id` (str): Unique identifier (e.g., `"MOV-5001"`).
* `title` (str): Movie title.
* `release_year` (int): Release year.
* `duration_minutes` (int): Runtime length.
* `synopsis` (str): Plot summary.
* `director_id` (str): Foreign key to Directors.
* `actor_ids` (List[str]): List of foreign keys to Actors.
* `genre_ids` (List[str]): List of foreign keys to Genres.
* `studio_id` (str): Foreign key to Studios.
* `streaming_platform_ids` (List[str]): List of foreign keys to Streaming Platforms.
* `country_id` (str): Foreign key to Countries.
* `language_id` (str): Foreign key to Languages.
* `average_rating` (float): Aggregate score (1.0 - 5.0).
* `vote_count` (int): Total ratings count.

### 3. Actors (`actors.json`)
* `actor_id` (str): Unique identifier (`"ACT-2001"`).
* `name` (str): Actor full name.
* `birth_year` (int): Year of birth.
* `nationality` (str): Country of origin.
* `known_for_movie_ids` (List[str]): Key filmography movie IDs.

### 4. Directors (`directors.json`)
* `director_id` (str): Unique identifier (`"DIR-3001"`).
* `name` (str): Director full name.
* `birth_year` (int): Year of birth.
* `nationality` (str): Country of origin.
* `signature_style` (str): Director hallmark style description.

### 5. Genres (`genres.json`)
* `genre_id` (str): Unique identifier (`"GNR-001"`).
* `name` (str): Genre name (e.g., "Sci-Fi", "Noir", "Drama").
* `description` (str): Overview of genre aesthetics.

### 6. Communities (`communities.json`)
* `community_id` (str): Unique identifier (`"COM-4001"`).
* `name` (str): Community name.
* `description` (str): Group purpose.
* `creator_id` (str): Foreign key to Users.
* `topic_genre_id` (Optional[str]): Primary genre tag.
* `member_count` (int): Member count.
* `created_date` (str): ISO format date.

### 7. Studios (`studios.json`)
* `studio_id` (str): Unique identifier (`"STD-7001"`).
* `name` (str): Studio name (e.g., "Warner Bros", "A24").
* `headquarters` (str): Location.

### 8. Streaming Platforms (`streaming_platforms.json`)
* `platform_id` (str): Unique identifier (`"PLT-8001"`).
* `name` (str): Platform name (e.g., "Netflix", "Criterion Channel").
* `website_url` (str): Platform URL.

### 9. Countries (`countries.json`)
* `country_id` (str): ISO country code (e.g., `"USA"`, `"FRA"`, `"JPN"`).
* `name` (str): Country full name.

### 10. Languages (`languages.json`)
* `language_id` (str): Language code (e.g., `"ENG"`, `"JPN"`, `"KOR"`).
* `name` (str): Language name.

### 11. Ratings (`ratings.json`)
* `rating_id` (str): Unique identifier (`"RTG-9001"`).
* `user_id` (str): Foreign key to Users.
* `movie_id` (str): Foreign key to Movies.
* `score` (float): Rating score (1.0 to 5.0).
* `timestamp` (str): ISO datetime string.

### 12. Reviews (`reviews.json`)
* `review_id` (str): Unique identifier (`"REV-9501"`).
* `user_id` (str): Foreign key to Users.
* `movie_id` (str): Foreign key to Movies.
* `review_text` (str): Review body.
* `likes_count` (int): User appreciation count.
* `timestamp` (str): ISO datetime string.

### 13. Watchlists (`watchlists.json`)
* `watchlist_id` (str): Unique identifier (`"WTL-6001"`).
* `user_id` (str): Foreign key to Users.
* `movie_ids` (List[str]): List of movie IDs in watchlist.
* `is_public` (bool): Visibility flag.
* `updated_at` (str): ISO datetime string.

### 14. Friendships (`friendships.json`)
* `friendship_id` (str): Unique identifier (`"FND-1001"`).
* `user_id_1` (str): Foreign key to Users.
* `user_id_2` (str): Foreign key to Users.
* `status` (str): Status (`"accepted"`, `"pending"`).
* `created_at` (str): ISO datetime string.

### 15. Awards (`awards.json`)
* `award_id` (str): Unique identifier (`"AWD-3001"`).
* `title` (str): Award title (e.g., "Best Director", "Palme d'Or").
* `year` (int): Year conferred.
* `movie_id` (Optional[str]): Recipient movie ID.
* `person_id` (Optional[str]): Recipient actor or director ID.

### 16. Activity Logs (`activity_logs.json`)
* `log_id` (str): Unique identifier (`"LOG-0001"`).
* `user_id` (str): Foreign key to Users.
* `action_type` (str): Action (`"RATED"`, `"REVIEWED"`, `"WATCHLISTED"`, `"JOINED_COMMUNITY"`).
* `target_id` (str): Target entity ID.
* `timestamp` (str): ISO datetime string.
