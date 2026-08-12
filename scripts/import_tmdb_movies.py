"""TMDB Movie Importer script for populating CineVerse database with real movie metadata and trailers."""

import sys
import os
import json
import logging
from pathlib import Path
from typing import Dict, List, Any, Optional

# Add workspace root to sys.path
root_dir = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(root_dir))

from src.database.database_manager import default_db_manager
from src.database.migrations import MigrationManager
from src.database.repository import MovieRepository, DirectorRepository, ActorRepository, GenreRepository
from src.services.tmdb_service import TMDBService

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
logger = logging.getLogger(__name__)

# Curated set of popular real movies with TMDB metadata, posters, backdrops, cast, & real YouTube trailer keys
CURATED_TMDB_MOVIES = [
    {
        "id": "m1",
        "tmdb_id": "157336",
        "title": "Interstellar",
        "original_title": "Interstellar",
        "release_year": 2014,
        "duration_minutes": 169,
        "synopsis": "The adventures of a group of explorers who make use of a newly discovered wormhole to surpass the limitations on human space travel and conquer the vast distances involved in an interstellar voyage.",
        "poster_path": "/gEU2QniE6E77NI6lCU6MxlNBvIx.jpg",
        "backdrop_path": "/xJHokMbljvjADYdit5fKSuVQwOZ.jpg",
        "average_rating": 4.8,
        "vote_count": 35400,
        "popularity": 142.5,
        "original_language": "en",
        "tagline": "Mankind was born on Earth. It was never meant to die here.",
        "youtube_video_id": "zSWdZVtXT7E",
        "director": "Christopher Nolan",
        "actors": ["Matthew McConaughey", "Anne Hathaway", "Jessica Chastain", "Michael Caine"],
        "genre": "Sci-Fi",
    },
    {
        "id": "m2",
        "tmdb_id": "155",
        "title": "The Dark Knight",
        "original_title": "The Dark Knight",
        "release_year": 2008,
        "duration_minutes": 152,
        "synopsis": "Batman raises the stakes in his war on crime. With the help of Lt. Jim Gordon and District Attorney Harvey Dent, Batman sets out to dismantle the remaining criminal organizations that plague the streets. The partnership proves to be effective, but they soon find themselves prey to a reign of chaos unleashed by a rising criminal mastermind known to the terrified citizens of Gotham as the Joker.",
        "poster_path": "/qJ2tW6WMUDux911r6m7haRef0WH.jpg",
        "backdrop_path": "/nMKFuGd2CShB0k2U6f9589d9hi9.jpg",
        "average_rating": 4.9,
        "vote_count": 32800,
        "popularity": 165.2,
        "original_language": "en",
        "tagline": "Welcome to a world without rules.",
        "youtube_video_id": "EXeTwQWrcwY",
        "director": "Christopher Nolan",
        "actors": ["Christian Bale", "Heath Ledger", "Aaron Eckhart", "Gary Oldman", "Maggie Gyllenhaal"],
        "genre": "Action",
    },
    {
        "id": "m3",
        "tmdb_id": "27205",
        "title": "Inception",
        "original_title": "Inception",
        "release_year": 2010,
        "duration_minutes": 148,
        "synopsis": "Cobb, a skilled thief who commits corporate espionage by infiltrating the subconscious of his targets is offered a chance to have his criminal history erased as payment for the implantation of another person's idea into a target's subconscious.",
        "poster_path": "/oYuLEW9W2iRuhh9vD1Su22B2hXy.jpg",
        "backdrop_path": "/8ZTVqvKDQ8emSGUEMjsS4yHAiaw.jpg",
        "average_rating": 4.8,
        "vote_count": 36100,
        "popularity": 138.7,
        "original_language": "en",
        "tagline": "Your mind is the scene of the crime.",
        "youtube_video_id": "YoHD9XEInc0",
        "director": "Christopher Nolan",
        "actors": ["Leonardo DiCaprio", "Joseph Gordon-Levitt", "Elliot Page", "Tom Hardy", "Ken Watanabe"],
        "genre": "Sci-Fi",
    },
    {
        "id": "m4",
        "tmdb_id": "872585",
        "title": "Oppenheimer",
        "original_title": "Oppenheimer",
        "release_year": 2023,
        "duration_minutes": 181,
        "synopsis": "The story of J. Robert Oppenheimer's role in the development of the atomic bomb during World War II.",
        "poster_path": "/8Gxv8gSFCU0XGDykEGvC2z9c6l2.jpg",
        "backdrop_path": "/fm6KqXrmjMQgrmLBrm9L9jR3tqM.jpg",
        "average_rating": 4.7,
        "vote_count": 8900,
        "popularity": 210.4,
        "original_language": "en",
        "tagline": "The world forever changes.",
        "youtube_video_id": "uYPbbksJxIg",
        "director": "Christopher Nolan",
        "actors": ["Cillian Murphy", "Emily Blunt", "Matt Damon", "Robert Downey Jr.", "Florence Pugh"],
        "genre": "Biography",
    },
    {
        "id": "m5",
        "tmdb_id": "693134",
        "title": "Dune: Part Two",
        "original_title": "Dune: Part Two",
        "release_year": 2024,
        "duration_minutes": 166,
        "synopsis": "Follow the mythic journey of Paul Atreides as he unites with Chani and the Fremen while on a warpath of revenge against the conspirators who destroyed his family.",
        "poster_path": "/1pdfLPoWB2VCGTmgRTHJOalNVgh.jpg",
        "backdrop_path": "/xOMo8BRK7PfcJv9JCnx7s52SuY.jpg",
        "average_rating": 4.8,
        "vote_count": 5200,
        "popularity": 280.9,
        "original_language": "en",
        "tagline": "Long live the fighters.",
        "youtube_video_id": "Way9Dexny3w",
        "director": "Denis Villeneuve",
        "actors": ["Timothée Chalamet", "Zendaya", "Rebecca Ferguson", "Javier Bardem", "Austin Butler"],
        "genre": "Sci-Fi",
    },
    {
        "id": "m6",
        "tmdb_id": "335984",
        "title": "Blade Runner 2049",
        "original_title": "Blade Runner 2049",
        "release_year": 2017,
        "duration_minutes": 164,
        "synopsis": "Thirty years after the events of the first film, a new blade runner, LAPD Officer K, unearths a long-buried secret that has the potential to plunge what's left of society into chaos.",
        "poster_path": "/gajva2L0rPYkEWjzgFlBXCAVBE5.jpg",
        "backdrop_path": "/sAtoMQ1hLwMeW3R6yA8L7Y83ClB.jpg",
        "average_rating": 4.6,
        "vote_count": 13200,
        "popularity": 95.4,
        "original_language": "en",
        "tagline": "There's still a page left to be written.",
        "youtube_video_id": "gCcx85zbxz4",
        "director": "Denis Villeneuve",
        "actors": ["Ryan Gosling", "Harrison Ford", "Ana de Armas", "Sylvia Hoeks", "Robin Wright"],
        "genre": "Sci-Fi",
    },
    {
        "id": "m7",
        "tmdb_id": "569094",
        "title": "Spider-Man: Across the Spider-Verse",
        "original_title": "Spider-Man: Across the Spider-Verse",
        "release_year": 2023,
        "duration_minutes": 140,
        "synopsis": "After reuniting with Gwen Stacy, Brooklyn's full-time, friendly neighborhood Spider-Man is catapulted across the Multiverse, where he encounters a team of Spider-People charged with protecting its very existence.",
        "poster_path": "/8Vt6mWEReuy4Of61Lnj5Xj704m8.jpg",
        "backdrop_path": "/4Hod12Lw23dY4vBpnsiUgGvVh57.jpg",
        "average_rating": 4.8,
        "vote_count": 6800,
        "popularity": 175.8,
        "original_language": "en",
        "tagline": "It's how you wear the mask that matters.",
        "youtube_video_id": "cqGjhVJWtEg",
        "director": "Joaquim Dos Santos",
        "actors": ["Shameik Moore", "Hailee Steinfeld", "Oscar Isaac", "Jake Johnson", "Issa Rae"],
        "genre": "Animation",
    },
    {
        "id": "m8",
        "tmdb_id": "299534",
        "title": "Avengers: Endgame",
        "original_title": "Avengers: Endgame",
        "release_year": 2019,
        "duration_minutes": 181,
        "synopsis": "After the devastating events of Avengers: Infinity War, the universe is in ruins due to the efforts of the Mad Titan, Thanos. With the help of remaining allies, the Avengers must assemble once more to reverse Thanos' actions and restore balance to the universe.",
        "poster_path": "/or06FN3Dka5tukK1e9sl16pB3iy.jpg",
        "backdrop_path": "/7RyHsO4yDXtBv1zUU3M19BEd8w4.jpg",
        "average_rating": 4.7,
        "vote_count": 24900,
        "popularity": 190.2,
        "original_language": "en",
        "tagline": "Part of the journey is the end.",
        "youtube_video_id": "TcMBFSGVi1c",
        "director": "Anthony Russo",
        "actors": ["Robert Downey Jr.", "Chris Evans", "Mark Ruffalo", "Chris Hemsworth", "Scarlett Johansson"],
        "genre": "Action",
    },
    {
        "id": "m9",
        "tmdb_id": "496243",
        "title": "Parasite",
        "original_title": "기생충",
        "release_year": 2019,
        "duration_minutes": 132,
        "synopsis": "All unemployed, Ki-taek's family takes peculiar interest in the wealthy and glamorous Parks for their livelihood until they get entangled in an unexpected incident.",
        "poster_path": "/7IiT9Z8fuYWZzcVJ9wUd12cVoGe.jpg",
        "backdrop_path": "/hiKmpZMGZsrkA3cdXiRjWF24g8o.jpg",
        "average_rating": 4.8,
        "vote_count": 17800,
        "popularity": 110.3,
        "original_language": "ko",
        "tagline": "Act like you own the place.",
        "youtube_video_id": "5xH0HfJHsaY",
        "director": "Bong Joon-ho",
        "actors": ["Song Kang-ho", "Lee Sun-kyun", "Cho Yeo-jeong", "Choi Woo-shik", "Park So-dam"],
        "genre": "Thriller",
    },
    {
        "id": "m10",
        "tmdb_id": "129",
        "title": "Spirited Away",
        "original_title": "千と千尋の神隠し",
        "release_year": 2001,
        "duration_minutes": 125,
        "synopsis": "A young girl, Chihiro, becomes trapped in a strange new world of spirits. When her parents undergo a mysterious transformation, she must call upon the courage she never knew she had to free her family.",
        "poster_path": "/39wmItE2ABW2fScGQVxM2yivFkt.jpg",
        "backdrop_path": "/Ab8JuOavChwAgEZyaqCPUdvuYv7.jpg",
        "average_rating": 4.9,
        "vote_count": 16200,
        "popularity": 125.6,
        "original_language": "ja",
        "tagline": "The tunnel led to a world beyond belief.",
        "youtube_video_id": "ByXuk9QqQkk",
        "director": "Hayao Miyazaki",
        "actors": ["Rumi Hiiragi", "Miyu Irino", "Mari Natsuki", "Takashi Naito"],
        "genre": "Animation",
    },
    {
        "id": "m11",
        "tmdb_id": "361743",
        "title": "Top Gun: Maverick",
        "original_title": "Top Gun: Maverick",
        "release_year": 2022,
        "duration_minutes": 130,
        "synopsis": "After thirty years of service as one of the Navy's top aviators, Pete 'Maverick' Mitchell is where he belongs, pushing the envelope as a courageous test pilot.",
        "poster_path": "/62HCioKUd2WQAaW2dF1y238rD4v.jpg",
        "backdrop_path": "/AaV1YIdWKnjAIAOe8UUKU33GUtX.jpg",
        "average_rating": 4.6,
        "vote_count": 8400,
        "popularity": 105.1,
        "original_language": "en",
        "tagline": "Feel the need.",
        "youtube_video_id": "giXco2jaZ_4",
        "director": "Joseph Kosinski",
        "actors": ["Tom Cruise", "Miles Teller", "Jennifer Connelly", "Jon Hamm", "Glen Powell"],
        "genre": "Action",
    },
    {
        "id": "m12",
        "tmdb_id": "346698",
        "title": "Barbie",
        "original_title": "Barbie",
        "release_year": 2023,
        "duration_minutes": 114,
        "synopsis": "Barbie and Ken are having the time of their lives in the colorful and seemingly perfect world of Barbie Land. However, when they get a chance to go to the real world, they soon discover the joys and perils of living among humans.",
        "poster_path": "/iuFNMS8U5cb6xfzi51utbdPUsvM.jpg",
        "backdrop_path": "/ctAVmH2nU5z0N4wJ5B64XgN6XgM.jpg",
        "average_rating": 4.4,
        "vote_count": 8700,
        "popularity": 145.2,
        "original_language": "en",
        "tagline": "She's everything. He's just Ken.",
        "youtube_video_id": "pBk4NYhWNMM",
        "director": "Greta Gerwig",
        "actors": ["Margot Robbie", "Ryan Gosling", "America Ferrera", "Kate McKinnon", "Will Ferrell"],
        "genre": "Comedy",
    },
]


def import_tmdb_movies():
    """Runs schema migrations and seeds real TMDB movie metadata & YouTube trailers into CineVerse DB."""
    logger.info("Initializing database migrations for TMDB integration...")
    db = default_db_manager
    mig_mgr = MigrationManager(db)
    mig_mgr.run_migrations()

    tmdb = TMDBService()

    movie_repo = MovieRepository(db)
    director_repo = DirectorRepository(db)
    actor_repo = ActorRepository(db)
    genre_repo = GenreRepository(db)

    imported_count = 0

    for item in CURATED_TMDB_MOVIES:
        tmdb_id = item.get("tmdb_id")
        movie_id = item.get("id")

        # Optional: Enrich live if TMDB_API_KEY is active
        live_details = tmdb.get_movie_details(tmdb_id) if tmdb.api_key else None
        if live_details:
            logger.info(f"Enriching '{item['title']}' live from TMDB API (ID {tmdb_id})...")
            item["synopsis"] = live_details.get("overview") or item["synopsis"]
            item["poster_path"] = live_details.get("poster_path") or item["poster_path"]
            item["backdrop_path"] = live_details.get("backdrop_path") or item["backdrop_path"]
            item["popularity"] = live_details.get("popularity") or item["popularity"]
            item["tagline"] = live_details.get("tagline") or item["tagline"]
            item["vote_count"] = live_details.get("vote_count") or item["vote_count"]
            if "vote_average" in live_details:
                item["average_rating"] = round(live_details["vote_average"] / 2.0, 1)

            # Extract trailer
            if "videos" in live_details:
                vid_id = tmdb.extract_youtube_trailer_id(live_details["videos"])
                if vid_id:
                    item["youtube_video_id"] = vid_id

        # 1. Upsert Director
        dir_name = item.get("director", "Christopher Nolan")
        existing_dir = director_repo.find_by({"name": dir_name}, limit=1)
        if existing_dir:
            director_id = existing_dir[0]["id"]
        else:
            director_id = f"d_{hash(dir_name) % 10000}"
            director_repo.create({"id": director_id, "name": dir_name})

        # 2. Upsert Genre
        genre_name = item.get("genre", "Sci-Fi")
        existing_g = genre_repo.get_by_name(genre_name)
        if existing_g:
            genre_id = existing_g["id"]
        else:
            genre_id = f"g_{hash(genre_name) % 10000}"
            genre_repo.create({"id": genre_id, "name": genre_name})

        # 3. Upsert Movie
        movie_payload = {
            "id": movie_id,
            "title": item["title"],
            "release_year": item["release_year"],
            "duration_minutes": item["duration_minutes"],
            "synopsis": item["synopsis"],
            "director_id": director_id,
            "average_rating": item["average_rating"],
            "vote_count": item["vote_count"],
            "tmdb_id": tmdb_id,
            "original_title": item["original_title"],
            "poster_path": item["poster_path"],
            "backdrop_path": item["backdrop_path"],
            "popularity": item["popularity"],
            "original_language": item["original_language"],
            "tagline": item["tagline"],
            "youtube_video_id": item["youtube_video_id"],
        }

        existing_m = movie_repo.get_by_id(movie_id)
        if existing_m:
            movie_repo.update(movie_id, movie_payload)
        else:
            movie_repo.create(movie_payload)

        # 4. Link movie_genres junction
        db.execute_query("DELETE FROM movie_genres WHERE movie_id = ?;", (movie_id,))
        db.execute_query("INSERT INTO movie_genres (movie_id, genre_id) VALUES (?, ?);", (movie_id, genre_id))

        # 5. Upsert Actors & movie_actors junction
        db.execute_query("DELETE FROM movie_actors WHERE movie_id = ?;", (movie_id,))
        for actor_name in item.get("actors", []):
            existing_act = actor_repo.get_by_name(actor_name)
            if existing_act:
                actor_id = existing_act["id"]
            else:
                actor_id = f"a_{hash(actor_name) % 100000}"
                actor_repo.create({"id": actor_id, "name": actor_name})

            db.execute_query("INSERT INTO movie_actors (movie_id, actor_id) VALUES (?, ?);", (movie_id, actor_id))

        imported_count += 1
        logger.info(f"Successfully imported movie: {item['title']} (TMDB ID {tmdb_id})")

    logger.info(f"Import complete! {imported_count} real movies populated into CineVerse DB.")


if __name__ == "__main__":
    import_tmdb_movies()
