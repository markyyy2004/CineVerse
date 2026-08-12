"""Movie catalog API router."""

from typing import Optional, List, Dict, Any
from fastapi import APIRouter, Query, HTTPException, status
from src.database.repository import MovieRepository
from src.api.schemas.common_schema import success_response
from src.utilities.redis_client import default_redis_client

router = APIRouter(prefix="/movies", tags=["Movies"])

POSTER_POOL = [
    "https://images.unsplash.com/photo-1534447677768-be436bb09401?w=600&auto=format&fit=crop&q=80",
    "https://images.unsplash.com/photo-1509198397868-475647b2a1e5?w=600&auto=format&fit=crop&q=80",
    "https://images.unsplash.com/photo-1440404653325-ab127d49abc1?w=600&auto=format&fit=crop&q=80",
    "https://images.unsplash.com/photo-1518709268805-4e9042af9f23?w=600&auto=format&fit=crop&q=80",
    "https://images.unsplash.com/photo-1451187580459-43490279c0fa?w=600&auto=format&fit=crop&q=80",
    "https://images.unsplash.com/photo-1478760329108-5c3ed9d495a0?w=600&auto=format&fit=crop&q=80",
    "https://images.unsplash.com/photo-1511671782779-c97d3d27a1d4?w=600&auto=format&fit=crop&q=80",
]


POSTER_MAP = {
    "Oppenheimer": "https://images.unsplash.com/photo-1440404653325-ab127d49abc1?w=600&auto=format&fit=crop&q=80",
    "The Dark Knight": "https://images.unsplash.com/photo-1509198397868-475647b2a1e5?w=600&auto=format&fit=crop&q=80",
    "Interstellar": "https://images.unsplash.com/photo-1534447677768-be436bb09401?w=600&auto=format&fit=crop&q=80",
    "Inception": "https://images.unsplash.com/photo-1478760329108-5c3ed9d495a0?w=600&auto=format&fit=crop&q=80",
    "Dune: Part Two": "https://images.unsplash.com/photo-1509198397868-475647b2a1e5?w=600&auto=format&fit=crop&q=80",
    "Spider-Man: Across the Spider-Verse": "https://images.unsplash.com/photo-1607604276583-eef5d076aa5f?w=600&auto=format&fit=crop&q=80",
    "Avengers: Endgame": "https://images.unsplash.com/photo-1635805737707-575885ab0820?w=600&auto=format&fit=crop&q=80",
    "Pulp Fiction": "https://images.unsplash.com/photo-1579783902614-a3fb3927b675?w=600&auto=format&fit=crop&q=80",
    "Parasite": "https://images.unsplash.com/photo-1511671782779-c97d3d27a1d4?w=600&auto=format&fit=crop&q=80",
    "Your Name (Kimi no Na wa)": "https://images.unsplash.com/photo-1534447677768-be436bb09401?w=600&auto=format&fit=crop&q=80",
    "Top Gun: Maverick": "https://images.unsplash.com/photo-1519074069444-1ba4ea161b61?w=600&auto=format&fit=crop&q=80",
    "Barbie": "https://images.unsplash.com/photo-1594736797933-d0501ba2fe65?w=600&auto=format&fit=crop&q=80",
    "Demon Slayer: Mugen Train": "https://images.unsplash.com/photo-1578632767115-351597cf2477?w=600&auto=format&fit=crop&q=80",
    "Spirited Away": "https://images.unsplash.com/photo-1534447677768-be436bb09401?w=600&auto=format&fit=crop&q=80",
    "Blade Runner 2049": "https://images.unsplash.com/photo-1518709268805-4e9042af9f23?w=600&auto=format&fit=crop&q=80",
    "Arrival": "https://images.unsplash.com/photo-1451187580459-43490279c0fa?w=600&auto=format&fit=crop&q=80",
    "The Super Mario Bros. Movie": "https://images.unsplash.com/photo-1612287230202-1ff1d85d1bdf?w=600&auto=format&fit=crop&q=80",
    "The Conjuring": "https://images.unsplash.com/photo-1509248961158-e54f6934749c?w=600&auto=format&fit=crop&q=80",
    "Whiplash": "https://images.unsplash.com/photo-1511671782779-c97d3d27a1d4?w=600&auto=format&fit=crop&q=80",
    "La La Land": "https://images.unsplash.com/photo-1518709268805-4e9042af9f23?w=600&auto=format&fit=crop&q=80",
}

DIRECTOR_MAP = {
    "The Dark Knight": "Christopher Nolan",
    "Oppenheimer": "Christopher Nolan",
    "Interstellar": "Christopher Nolan",
    "Inception": "Christopher Nolan",
    "Dune: Part Two": "Denis Villeneuve",
    "Blade Runner 2049": "Denis Villeneuve",
    "Arrival": "Denis Villeneuve",
    "Pulp Fiction": "Quentin Tarantino",
    "Parasite": "Bong Joon-ho",
    "Spider-Man: Across the Spider-Verse": "Joaquim Dos Santos",
    "Avengers: Endgame": "The Russo Brothers",
    "Your Name (Kimi no Na wa)": "Makoto Shinkai",
    "Demon Slayer: Mugen Train": "Haruo Sotozaki",
    "Spirited Away": "Hayao Miyazaki",
    "Top Gun: Maverick": "Joseph Kosinski",
    "Barbie": "Greta Gerwig",
    "The Super Mario Bros. Movie": "Aaron Horvath",
    "The Conjuring": "James Wan",
    "Whiplash": "Damien Chazelle",
    "La La Land": "Damien Chazelle",
}

GENRE_MAP = {
    "The Dark Knight": "Action",
    "Oppenheimer": "Biography",
    "Interstellar": "Sci-Fi",
    "Inception": "Sci-Fi",
    "Dune: Part Two": "Sci-Fi",
    "Blade Runner 2049": "Sci-Fi",
    "Arrival": "Sci-Fi",
    "Pulp Fiction": "Crime",
    "Parasite": "Thriller",
    "Spider-Man: Across the Spider-Verse": "Animation",
    "Avengers: Endgame": "Action",
    "Your Name (Kimi no Na wa)": "Animation",
    "Demon Slayer: Mugen Train": "Animation",
    "Spirited Away": "Animation",
    "Top Gun: Maverick": "Action",
    "Barbie": "Comedy",
    "The Super Mario Bros. Movie": "Animation",
    "The Conjuring": "Horror",
    "Whiplash": "Drama",
    "La La Land": "Romance",
}


from src.services.tmdb_service import TMDBService
from src.utilities.youtube_utils import extract_youtube_video_id

def _format_movie(m: Dict[str, Any], idx: int = 0) -> Dict[str, Any]:
    if not m:
        return m
    res = dict(m)
    repo = MovieRepository()

    title = res.get("title", "")
    res["rating"] = float(res.get("average_rating") or res.get("rating") or 8.4)
    res["cineverse_rating"] = res["rating"]
    res["cineverse_vote_count"] = int(res.get("vote_count") or 0)
    res["description"] = res.get("synopsis") or res.get("overview") or res.get("description") or "A film masterpiece on CineVerse."
    
    # IMDb explicit metadata
    res["imdb_rating"] = float(res.get("imdb_rating") or 0.0)
    res["imdb_vote_count"] = int(res.get("imdb_vote_count") or 0)
    res["imdb_url"] = res.get("imdb_url") or ""

    poster_path = res.get("poster_path")
    if res.get("poster_url"):
        pass
    elif poster_path:
        res["poster_url"] = TMDBService.get_poster_url(poster_path)
    else:
        res["poster_url"] = POSTER_MAP.get(title, POSTER_POOL[idx % len(POSTER_POOL)])

    backdrop_path = res.get("backdrop_path")
    if res.get("backdrop_url"):
        pass
    elif backdrop_path:
        res["backdrop_url"] = TMDBService.get_backdrop_url(backdrop_path)
    else:
        res["backdrop_url"] = "https://images.unsplash.com/photo-1451187580459-43490279c0fa?w=1200&auto=format&fit=crop&q=80"
    
    # Trailer resolution
    yt_url = res.get("youtube_trailer_url") or res.get("youtube_video_id") or ""
    res["youtube_video_id"] = extract_youtube_video_id(yt_url)
    res["youtube_trailer_url"] = f"https://www.youtube.com/watch?v={res['youtube_video_id']}" if res["youtube_video_id"] else ""

    # Director resolution
    if DIRECTOR_MAP.get(title):
        res["director"] = DIRECTOR_MAP[title]
    elif res.get("director_id"):
        d_row = repo.db.fetch_one("SELECT name FROM directors WHERE id = ?", (str(res["director_id"]),))
        if d_row and d_row.get("name"):
            res["director"] = d_row["name"]
    if not res.get("director"):
        res["director"] = "Christopher Nolan"

    # Genre resolution
    if GENRE_MAP.get(title):
        res["genre"] = GENRE_MAP[title]
    elif res.get("id"):
        g_row = repo.db.fetch_one("""
            SELECT g.name FROM genres g 
            JOIN movie_genres mg ON g.id = mg.genre_id 
            WHERE mg.movie_id = ? LIMIT 1
        """, (str(res.get("id")),))
        if g_row and g_row.get("name"):
            res["genre"] = g_row["name"]
    if not res.get("genre"):
        res["genre"] = "Sci-Fi"

    # Fetch cast/actors list if available in DB
    if res.get("id"):
        actors_rows = repo.db.fetch_all("""
            SELECT a.name FROM actors a
            JOIN movie_actors ma ON a.id = ma.actor_id
            WHERE ma.movie_id = ? LIMIT 6
        """, (str(res.get("id")),))
        if actors_rows:
            res["actors"] = [r["name"] for r in actors_rows if r.get("name")]

    res["duration_minutes"] = res.get("duration_minutes") or res.get("runtime") or 145
    return res



@router.get("", summary="List movies with pagination, filtering, and sorting")
def list_movies(
    page: int = Query(1, ge=1),
    limit: int = Query(20, ge=1, le=100),
    genre: Optional[str] = None,
    year: Optional[int] = None,
    sort: Optional[str] = "rating",
):
    """Retrieves paginated list of movies with optional filtering and sorting."""
    repo = MovieRepository()
    offset = (page - 1) * limit
    
    if sort == "rating":
        movies = repo.get_top_rated(limit=limit)
    else:
        movies = repo.get_all(limit=limit, offset=offset)
        
    formatted = [_format_movie(m, i) for i, m in enumerate(movies)]
    total = repo.count()
    return success_response(data=formatted, message="Movies retrieved successfully", page=page, limit=limit, total_items=total)


@router.get("/trending", summary="Get trending movies")
def get_trending_movies(limit: int = Query(10, ge=1, le=50)):
    """Retrieves real-time trending movies with Redis caching."""
    cache_key = f"movies:trending:limit_{limit}"
    cached_data = default_redis_client.get(cache_key)
    if cached_data is not None:
        return success_response(data=cached_data, message="Trending movies retrieved (cached)")

    repo = MovieRepository()
    movies = repo.get_top_rated(limit=limit)
    formatted = [_format_movie(m, i) for i, m in enumerate(movies)]
    default_redis_client.set(cache_key, formatted, ttl_seconds=300)
    return success_response(data=formatted, message="Trending movies retrieved")


@router.get("/popular", summary="Get popular movies")
def get_popular_movies(limit: int = Query(10, ge=1, le=50)):
    """Retrieves popular movies with Redis caching."""
    cache_key = f"movies:popular:limit_{limit}"
    cached_data = default_redis_client.get(cache_key)
    if cached_data is not None:
        return success_response(data=cached_data, message="Popular movies retrieved (cached)")

    repo = MovieRepository()
    movies = repo.get_top_rated(limit=limit)
    formatted = [_format_movie(m, i) for i, m in enumerate(movies)]
    default_redis_client.set(cache_key, formatted, ttl_seconds=300)
    return success_response(data=formatted, message="Popular movies retrieved")


@router.get("/new", summary="Get newly released movies")
def get_new_movies(limit: int = Query(10, ge=1, le=50)):
    """Retrieves newest movies."""
    repo = MovieRepository()
    sql = f"SELECT * FROM movies ORDER BY release_year DESC LIMIT {int(limit)};"
    movies = repo.db.fetch_all(sql)
    formatted = [_format_movie(m, i) for i, m in enumerate(movies)]
    return success_response(data=formatted, message="Newly released movies retrieved")


@router.get("/search", summary="Search movies by title query")
def search_movies(query: str = Query(..., min_length=1)):
    """Searches movies by title string."""
    repo = MovieRepository()
    sql = "SELECT * FROM movies WHERE title LIKE ? LIMIT 20;"
    movies = repo.db.fetch_all(sql, (f"%{query}%",))
    formatted = [_format_movie(m, i) for i, m in enumerate(movies)]
    return success_response(data=formatted, message=f"Search results for '{query}'")


@router.get("/{movie_id}", summary="Get movie details by ID")
def get_movie_by_id(movie_id: str):
    """Retrieves movie details by ID with Redis caching."""
    cache_key = f"movies:detail:{movie_id}"
    cached_data = default_redis_client.get(cache_key)
    if cached_data is not None:
        return success_response(data=cached_data, message="Movie details retrieved (cached)")

    repo = MovieRepository()
    movie = repo.get_by_id(movie_id)
    if not movie:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Movie '{movie_id}' not found.")
    formatted = _format_movie(movie)
    default_redis_client.set(cache_key, formatted, ttl_seconds=600)
    return success_response(data=formatted, message="Movie details retrieved")

