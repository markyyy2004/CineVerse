"""Populate Real Pop-Culture Movies into Raw, Cleaned, and SQLite cineverse.db."""

import json
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

# 1. CURATED REAL POP-CULTURE MOVIES DATASET
REAL_MOVIES = [
    {
        "id": "1",
        "title": "Oppenheimer",
        "release_year": 2023,
        "genre": "Biography",
        "imdb_rating": 8.9,
        "runtime": 180,
        "director": "Christopher Nolan",
        "overview": "The story of American scientist J. Robert Oppenheimer and his role in the development of the atomic bomb during World War II.",
        "poster_url": "https://images.unsplash.com/photo-1440404653325-ab127d49abc1?w=600&auto=format&fit=crop&q=80",
        "backdrop_url": "https://images.unsplash.com/photo-1469474968028-56623f02e42e?w=1200&auto=format&fit=crop&q=80",
        "vote_count": 250000,
    },
    {
        "id": "2",
        "title": "The Dark Knight",
        "release_year": 2008,
        "genre": "Action",
        "imdb_rating": 9.0,
        "runtime": 152,
        "director": "Christopher Nolan",
        "overview": "When the menace known as the Joker wreaks havoc and chaos on the people of Gotham, Batman must accept one of the greatest psychological tests.",
        "poster_url": "https://images.unsplash.com/photo-1509198397868-475647b2a1e5?w=600&auto=format&fit=crop&q=80",
        "backdrop_url": "https://images.unsplash.com/photo-1518709268805-4e9042af9f23?w=1200&auto=format&fit=crop&q=80",
        "vote_count": 320000,
    },
    {
        "id": "3",
        "title": "Interstellar",
        "release_year": 2014,
        "genre": "Sci-Fi",
        "imdb_rating": 8.7,
        "runtime": 169,
        "director": "Christopher Nolan",
        "overview": "When Earth becomes uninhabitable in the future, a farmer and ex-NASA pilot, Joseph Cooper, is tasked to pilot a spacecraft to find a new planet.",
        "poster_url": "https://images.unsplash.com/photo-1534447677768-be436bb09401?w=600&auto=format&fit=crop&q=80",
        "backdrop_url": "https://images.unsplash.com/photo-1451187580459-43490279c0fa?w=1200&auto=format&fit=crop&q=80",
        "vote_count": 290000,
    },
    {
        "id": "4",
        "title": "Inception",
        "release_year": 2010,
        "genre": "Sci-Fi",
        "imdb_rating": 8.8,
        "runtime": 148,
        "director": "Christopher Nolan",
        "overview": "A thief who steals corporate secrets through dream-sharing technology is given the inverse task of planting an idea into the mind of a C.E.O.",
        "poster_url": "https://images.unsplash.com/photo-1478760329108-5c3ed9d495a0?w=600&auto=format&fit=crop&q=80",
        "backdrop_url": "https://images.unsplash.com/photo-1518709268805-4e9042af9f23?w=1200&auto=format&fit=crop&q=80",
        "vote_count": 310000,
    },
    {
        "id": "5",
        "title": "Dune: Part Two",
        "release_year": 2024,
        "genre": "Sci-Fi",
        "imdb_rating": 8.6,
        "runtime": 166,
        "director": "Denis Villeneuve",
        "overview": "Paul Atreides unites with Chani and the Fremen while seeking revenge against the conspirators who destroyed his family.",
        "poster_url": "https://images.unsplash.com/photo-1509198397868-475647b2a1e5?w=600&auto=format&fit=crop&q=80",
        "backdrop_url": "https://images.unsplash.com/photo-1518709268805-4e9042af9f23?w=1200&auto=format&fit=crop&q=80",
        "vote_count": 180000,
    },
    {
        "id": "6",
        "title": "Spider-Man: Across the Spider-Verse",
        "release_year": 2023,
        "genre": "Animation",
        "imdb_rating": 8.6,
        "runtime": 140,
        "director": "Joaquim Dos Santos",
        "overview": "Miles Morales catapults across the Multiverse, encountering a team of Spider-People charged with protecting its existence.",
        "poster_url": "https://images.unsplash.com/photo-1607604276583-eef5d076aa5f?w=600&auto=format&fit=crop&q=80",
        "backdrop_url": "https://images.unsplash.com/photo-1635805737707-575885ab0820?w=1200&auto=format&fit=crop&q=80",
        "vote_count": 210000,
    },
    {
        "id": "7",
        "title": "Avengers: Endgame",
        "release_year": 2019,
        "genre": "Action",
        "imdb_rating": 8.4,
        "runtime": 181,
        "director": "The Russo Brothers",
        "overview": "After the devastating events of Infinity War, the universe is in ruins. With the help of remaining allies, the Avengers assemble once more.",
        "poster_url": "https://images.unsplash.com/photo-1635805737707-575885ab0820?w=600&auto=format&fit=crop&q=80",
        "backdrop_url": "https://images.unsplash.com/photo-1518709268805-4e9042af9f23?w=1200&auto=format&fit=crop&q=80",
        "vote_count": 280000,
    },
    {
        "id": "8",
        "title": "Pulp Fiction",
        "release_year": 1994,
        "genre": "Crime",
        "imdb_rating": 8.9,
        "runtime": 154,
        "director": "Quentin Tarantino",
        "overview": "The lives of two mob hitmen, a boxer, a gangster and his wife, and a pair of diner bandits intertwine in four tales of violence and redemption.",
        "poster_url": "https://images.unsplash.com/photo-1579783902614-a3fb3927b675?w=600&auto=format&fit=crop&q=80",
        "backdrop_url": "https://images.unsplash.com/photo-1478760329108-5c3ed9d495a0?w=1200&auto=format&fit=crop&q=80",
        "vote_count": 340000,
    },
    {
        "id": "9",
        "title": "Parasite",
        "release_year": 2019,
        "genre": "Thriller",
        "imdb_rating": 8.5,
        "runtime": 132,
        "director": "Bong Joon-ho",
        "overview": "Greed and class discrimination threaten the newly formed symbiotic relationship between the wealthy Park family and the destitute Kim clan.",
        "poster_url": "https://images.unsplash.com/photo-1511671782779-c97d3d27a1d4?w=600&auto=format&fit=crop&q=80",
        "backdrop_url": "https://images.unsplash.com/photo-1451187580459-43490279c0fa?w=1200&auto=format&fit=crop&q=80",
        "vote_count": 220000,
    },
    {
        "id": "10",
        "title": "Your Name (Kimi no Na wa)",
        "release_year": 2016,
        "genre": "Animation",
        "imdb_rating": 8.4,
        "runtime": 106,
        "director": "Makoto Shinkai",
        "overview": "Two teenagers share a profound, magical connection upon discovering they are swapping bodies across space and time.",
        "poster_url": "https://images.unsplash.com/photo-1534447677768-be436bb09401?w=600&auto=format&fit=crop&q=80",
        "backdrop_url": "https://images.unsplash.com/photo-1451187580459-43490279c0fa?w=1200&auto=format&fit=crop&q=80",
        "vote_count": 190000,
    },
    {
        "id": "11",
        "title": "Top Gun: Maverick",
        "release_year": 2022,
        "genre": "Action",
        "imdb_rating": 8.3,
        "runtime": 130,
        "director": "Joseph Kosinski",
        "overview": "After thirty years, Maverick is still pushing the envelope as a top naval aviator, confronting the ghosts of his past.",
        "poster_url": "https://images.unsplash.com/photo-1519074069444-1ba4ea161b61?w=600&auto=format&fit=crop&q=80",
        "backdrop_url": "https://images.unsplash.com/photo-1451187580459-43490279c0fa?w=1200&auto=format&fit=crop&q=80",
        "vote_count": 200000,
    },
    {
        "id": "12",
        "title": "Barbie",
        "release_year": 2023,
        "genre": "Comedy",
        "imdb_rating": 7.3,
        "runtime": 114,
        "director": "Greta Gerwig",
        "overview": "Barbie and Ken leave Barbieland to discover the joy and perils of living among humans in the real world.",
        "poster_url": "https://images.unsplash.com/photo-1594736797933-d0501ba2fe65?w=600&auto=format&fit=crop&q=80",
        "backdrop_url": "https://images.unsplash.com/photo-1518709268805-4e9042af9f23?w=1200&auto=format&fit=crop&q=80",
        "vote_count": 175000,
    },
    {
        "id": "13",
        "title": "Demon Slayer: Mugen Train",
        "release_year": 2020,
        "genre": "Animation",
        "imdb_rating": 8.2,
        "runtime": 117,
        "director": "Haruo Sotozaki",
        "overview": "Tanjiro and the Demon Slayer Corps join Flame Hashira Rengoku to face a deadly demon aboard the Mugen Train.",
        "poster_url": "https://images.unsplash.com/photo-1578632767115-351597cf2477?w=600&auto=format&fit=crop&q=80",
        "backdrop_url": "https://images.unsplash.com/photo-1534447677768-be436bb09401?w=1200&auto=format&fit=crop&q=80",
        "vote_count": 150000,
    },
    {
        "id": "14",
        "title": "Spirited Away",
        "release_year": 2001,
        "genre": "Animation",
        "imdb_rating": 8.6,
        "runtime": 125,
        "director": "Hayao Miyazaki",
        "overview": "During her family's move to the suburbs, a 10-year-old girl wanders into a world ruled by gods, witches, and spirits.",
        "poster_url": "https://images.unsplash.com/photo-1534447677768-be436bb09401?w=600&auto=format&fit=crop&q=80",
        "backdrop_url": "https://images.unsplash.com/photo-1451187580459-43490279c0fa?w=1200&auto=format&fit=crop&q=80",
        "vote_count": 260000,
    },
    {
        "id": "15",
        "title": "Blade Runner 2049",
        "release_year": 2017,
        "genre": "Sci-Fi",
        "imdb_rating": 8.0,
        "runtime": 164,
        "director": "Denis Villeneuve",
        "overview": "Young Blade Runner K discovers a long-buried secret that leads him to track down former Blade Runner Rick Deckard.",
        "poster_url": "https://images.unsplash.com/photo-1518709268805-4e9042af9f23?w=600&auto=format&fit=crop&q=80",
        "backdrop_url": "https://images.unsplash.com/photo-1509198397868-475647b2a1e5?w=1200&auto=format&fit=crop&q=80",
        "vote_count": 230000,
    },
    {
        "id": "16",
        "title": "Arrival",
        "release_year": 2016,
        "genre": "Sci-Fi",
        "imdb_rating": 7.9,
        "runtime": 116,
        "director": "Denis Villeneuve",
        "overview": "A linguist works with the military to communicate with alien lifeforms after twelve mysterious spacecraft appear around the world.",
        "poster_url": "https://images.unsplash.com/photo-1451187580459-43490279c0fa?w=600&auto=format&fit=crop&q=80",
        "backdrop_url": "https://images.unsplash.com/photo-1534447677768-be436bb09401?w=1200&auto=format&fit=crop&q=80",
        "vote_count": 195000,
    },
    {
        "id": "17",
        "title": "The Super Mario Bros. Movie",
        "release_year": 2023,
        "genre": "Animation",
        "imdb_rating": 7.0,
        "runtime": 92,
        "director": "Aaron Horvath",
        "overview": "A Brooklyn plumber named Mario travels through the Mushroom Kingdom with princess Peach to find his brother Luigi.",
        "poster_url": "https://images.unsplash.com/photo-1612287230202-1ff1d85d1bdf?w=600&auto=format&fit=crop&q=80",
        "backdrop_url": "https://images.unsplash.com/photo-1518709268805-4e9042af9f23?w=1200&auto=format&fit=crop&q=80",
        "vote_count": 160000,
    },
    {
        "id": "18",
        "title": "The Conjuring",
        "release_year": 2013,
        "genre": "Horror",
        "imdb_rating": 7.5,
        "runtime": 112,
        "director": "James Wan",
        "overview": "Paranormal investigators Ed and Lorraine Warren work to help a family terrorized by a dark presence in their farmhouse.",
        "poster_url": "https://images.unsplash.com/photo-1509248961158-e54f6934749c?w=600&auto=format&fit=crop&q=80",
        "backdrop_url": "https://images.unsplash.com/photo-1478760329108-5c3ed9d495a0?w=1200&auto=format&fit=crop&q=80",
        "vote_count": 185000,
    },
    {
        "id": "19",
        "title": "Whiplash",
        "release_year": 2014,
        "genre": "Drama",
        "imdb_rating": 8.5,
        "runtime": 106,
        "director": "Damien Chazelle",
        "overview": "A promising young drummer enlists at a cut-throat music conservatory where his dreams of greatness are mentored by an instructor.",
        "poster_url": "https://images.unsplash.com/photo-1511671782779-c97d3d27a1d4?w=600&auto=format&fit=crop&q=80",
        "backdrop_url": "https://images.unsplash.com/photo-1440404653325-ab127d49abc1?w=1200&auto=format&fit=crop&q=80",
        "vote_count": 215000,
    },
    {
        "id": "20",
        "title": "La La Land",
        "release_year": 2016,
        "genre": "Romance",
        "imdb_rating": 8.0,
        "runtime": 128,
        "director": "Damien Chazelle",
        "overview": "While navigating their careers in Los Angeles, a pianist and an actress fall in love while attempting to reconcile their aspirations.",
        "poster_url": "https://images.unsplash.com/photo-1518709268805-4e9042af9f23?w=600&auto=format&fit=crop&q=80",
        "backdrop_url": "https://images.unsplash.com/photo-1509198397868-475647b2a1e5?w=1200&auto=format&fit=crop&q=80",
        "vote_count": 190000,
    }
]

def main():
    db_path = BASE_DIR / "data" / "cineverse.db"
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    # Update or replace top movies in database
    for m in REAL_MOVIES:
        cursor.execute("""
            INSERT OR REPLACE INTO movies 
            (id, title, release_year, duration_minutes, synopsis, average_rating, vote_count)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (
            m["id"],
            m["title"],
            m["release_year"],
            m["runtime"],
            m["overview"],
            m["imdb_rating"],
            m["vote_count"]
        ))

        # Check director ID in directors table
        cursor.execute("SELECT id FROM directors WHERE name = ?", (m["director"],))
        d_row = cursor.fetchone()
        if d_row:
            d_id = d_row[0]
        else:
            d_id = f"d_{m['id']}"
            cursor.execute("INSERT OR IGNORE INTO directors (id, name) VALUES (?, ?)", (d_id, m["director"]))
        
        cursor.execute("UPDATE movies SET director_id = ? WHERE id = ?", (d_id, m["id"]))

        # Check genre in genres table
        cursor.execute("SELECT id FROM genres WHERE name = ?", (m["genre"],))
        g_row = cursor.fetchone()
        if g_row:
            g_id = g_row[0]
        else:
            g_id = f"g_{m['id']}"
            cursor.execute("INSERT OR IGNORE INTO genres (id, name) VALUES (?, ?)", (g_id, m["genre"]))
        
        cursor.execute("INSERT OR REPLACE INTO movie_genres (movie_id, genre_id) VALUES (?, ?)", (m["id"], g_id))

    conn.commit()
    conn.close()
    print("Real Pop Culture Movies successfully seeded into SQLite cineverse.db!")

if __name__ == "__main__":
    main()
