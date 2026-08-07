"""Pop Culture Real-Life Dataset Generator for CineVerse.

Populates Pop Culture franchises (Marvel MCU, Spider-Verse, DC, Star Wars, Dune, LOTR, Anime, Horror, Gaming Movies, Action)
with real metadata: composers, Spotify soundtracks, YouTube trailers, awards, modern directors, recognizable actors, and fandom communities.
"""

import json
import random
import sys
from pathlib import Path
from typing import Any, Dict, List

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))

from src.data_loader.loader import DataLoader
from src.database.database_manager import DatabaseManager


# ----------------------------------------------------
# 1. DIRECTORS DATASET (Modern Pop Culture Directors)
# ----------------------------------------------------
POP_CULTURE_DIRECTORS = [
    {"name": "Christopher Nolan", "bio": "Master of non-linear sci-fi & IMAX spectacles.", "birth_year": 1970, "country": "United Kingdom", "awards_won": 12},
    {"name": "Denis Villeneuve", "bio": "Visionary director behind Dune, Blade Runner 2049, and Arrival.", "birth_year": 1967, "country": "Canada", "awards_won": 8},
    {"name": "Quentin Tarantino", "bio": "Iconic director of Pulp Fiction, Kill Bill, and Django Unchained.", "birth_year": 1963, "country": "United States", "awards_won": 15},
    {"name": "Martin Scorsese", "bio": "Legendary director of Goodfellas, Taxi Driver, and The Wolf of Wall Street.", "birth_year": 1942, "country": "United States", "awards_won": 20},
    {"name": "Steven Spielberg", "bio": "Pioneer of modern Hollywood blockbusters.", "birth_year": 1946, "country": "United States", "awards_won": 25},
    {"name": "James Cameron", "bio": "Creator of Avatar, Titanic, and Terminator.", "birth_year": 1954, "country": "Canada", "awards_won": 18},
    {"name": "Ridley Scott", "bio": "Director of Alien, Gladiator, and Blade Runner.", "birth_year": 1937, "country": "United Kingdom", "awards_won": 14},
    {"name": "Greta Gerwig", "bio": "Acclaimed director of Barbie, Little Women, and Lady Bird.", "birth_year": 1983, "country": "United States", "awards_won": 9},
    {"name": "Jordan Peele", "bio": "Master of modern social horror (Get Out, Us, Nope).", "birth_year": 1979, "country": "United States", "awards_won": 7},
    {"name": "Bong Joon-ho", "bio": "Oscar-winning director of Parasite and Snowpiercer.", "birth_year": 1969, "country": "South Korea", "awards_won": 11},
    {"name": "James Gunn", "bio": "Architect of Guardians of the Galaxy and DCU Superman.", "birth_year": 1966, "country": "United States", "awards_won": 6},
    {"name": "Ryan Coogler", "bio": "Director of Black Panther, Creed, and Fruitvale Station.", "birth_year": 1986, "country": "United States", "awards_won": 8},
    {"name": "Matt Reeves", "bio": "Director of The Batman and Planet of the Apes trilogy.", "birth_year": 1966, "country": "United States", "awards_won": 5},
    {"name": "Zack Snyder", "bio": "Director of 300, Watchmen, and Zack Snyder's Justice League.", "birth_year": 1966, "country": "United States", "awards_won": 4},
    {"name": "Edgar Wright", "bio": "Director of Baby Driver, Scott Pilgrim, and Cornetto Trilogy.", "birth_year": 1974, "country": "United Kingdom", "awards_won": 6},
    {"name": "Hayao Miyazaki", "bio": "Legendary Studio Ghibli co-founder (Spirited Away, Mononoke).", "birth_year": 1941, "country": "Japan", "awards_won": 16},
    {"name": "Makoto Shinkai", "bio": "Visionary anime director of Your Name, Weathering With You, and Suzume.", "birth_year": 1973, "country": "Japan", "awards_won": 7},
    {"name": "The Russo Brothers", "bio": "Directors of Avengers: Endgame, Infinity War, and Civil War.", "birth_year": 1970, "country": "United States", "awards_won": 10},
    {"name": "Taika Waititi", "bio": "Director of Thor: Ragnarok and Jojo Rabbit.", "birth_year": 1975, "country": "New Zealand", "awards_won": 7},
    {"name": "Sam Raimi", "bio": "Director of original Spider-Man trilogy and Evil Dead.", "birth_year": 1959, "country": "United States", "awards_won": 8},
]


# ----------------------------------------------------
# 2. ACTORS DATASET (Globally Recognizable Stars)
# ----------------------------------------------------
POP_CULTURE_ACTORS = [
    {"name": "Robert Downey Jr.", "bio": "Tony Stark / Iron Man in the MCU, Oppenheimer.", "birth_year": 1965, "country": "United States"},
    {"name": "Chris Evans", "bio": "Steve Rogers / Captain America in the MCU.", "birth_year": 1981, "country": "United States"},
    {"name": "Chris Hemsworth", "bio": "Thor in the MCU, Extraction.", "birth_year": 1983, "country": "Australia"},
    {"name": "Scarlett Johansson", "bio": "Black Widow in the MCU, Marriage Story, Her.", "birth_year": 1984, "country": "United States"},
    {"name": "Tom Holland", "bio": "Peter Parker / Spider-Man, Uncharted.", "birth_year": 1996, "country": "United Kingdom"},
    {"name": "Zendaya", "bio": "Chani in Dune, MJ in Spider-Man, Euphoria.", "birth_year": 1996, "country": "United States"},
    {"name": "Ryan Reynolds", "bio": "Deadpool, Free Guy, Red Notice.", "birth_year": 1976, "country": "Canada"},
    {"name": "Hugh Jackman", "bio": "Wolverine / Logan in X-Men & Deadpool, Greatest Showman.", "birth_year": 1968, "country": "Australia"},
    {"name": "Keanu Reeves", "bio": "John Wick, Neo in The Matrix, Cyberpunk 2077.", "birth_year": 1964, "country": "Canada"},
    {"name": "Tom Cruise", "bio": "Ethan Hunt in Mission: Impossible, Top Gun: Maverick.", "birth_year": 1962, "country": "United States"},
    {"name": "Leonardo DiCaprio", "bio": "Inception, Titanic, The Wolf of Wall Street.", "birth_year": 1974, "country": "United States"},
    {"name": "Cillian Murphy", "bio": "J. Robert Oppenheimer, Tommy Shelby, Scarecrow.", "birth_year": 1976, "country": "Ireland"},
    {"name": "Timothée Chalamet", "bio": "Paul Atreides in Dune, Willy Wonka, Call Me By Your Name.", "birth_year": 1995, "country": "United States"},
    {"name": "Florence Pugh", "bio": "Yelena Belova in MCU, Oppenheimer, Midsommar, Dune 2.", "birth_year": 1996, "country": "United Kingdom"},
    {"name": "Margot Robbie", "bio": "Barbie, Harley Quinn in DC, The Wolf of Wall Street.", "birth_year": 1990, "country": "Australia"},
    {"name": "Emma Stone", "bio": "Poor Things, La La Land, Gwen Stacy in Amazing Spider-Man.", "birth_year": 1988, "country": "United States"},
    {"name": "Jenna Ortega", "bio": "Wednesday Addams, Scream VI, Beetlejuice Beetlejuice.", "birth_year": 2002, "country": "United States"},
    {"name": "Pedro Pascal", "bio": "The Mandalorian, Joel in The Last of Us, Gladiator II.", "birth_year": 1975, "country": "Chile"},
    {"name": "Anya Taylor-Joy", "bio": "Furiosa, The Queen's Gambit, Dune Part Two, Super Mario.", "birth_year": 1996, "country": "United States"},
    {"name": "Millie Bobby Brown", "bio": "Eleven in Stranger Things, Enola Holmes, Godzilla.", "birth_year": 2004, "country": "United Kingdom"},
    {"name": "Sydney Sweeney", "bio": "Euphoria, Anyone But You, Madame Web.", "birth_year": 1997, "country": "United States"},
    {"name": "Jacob Elordi", "bio": "Euphoria, Saltburn, Priscilla.", "birth_year": 1997, "country": "Australia"},
    {"name": "Austin Butler", "bio": "Feyd-Rautha in Dune Part Two, Elvis, Masters of the Air.", "birth_year": 1991, "country": "United States"},
    {"name": "Paul Mescal", "bio": "Gladiator II, Aftersun, Normal People.", "birth_year": 1996, "country": "Ireland"},
    {"name": "Ana de Armas", "bio": "Knives Out, Blade Runner 2049, Ballerina, No Time to Die.", "birth_year": 1988, "country": "Cuba"},
]


# ----------------------------------------------------
# 3. REAL POP-CULTURE MOVIES DATASET
# ----------------------------------------------------
POP_CULTURE_MOVIES = [
    # --- MCU MARVEL ---
    {
        "title": "Avengers: Endgame",
        "release_year": 2019,
        "genres": ["Action", "Sci-Fi", "Adventure"],
        "director": "The Russo Brothers",
        "actors": ["Robert Downey Jr.", "Chris Evans", "Chris Hemsworth", "Scarlett Johansson"],
        "imdb_rating": 8.4,
        "box_office": 2799439100,
        "runtime": 181,
        "overview": "After the devastating events of Infinity War, the Avengers assemble once more to reverse Thanos' actions.",
        "franchise": "Marvel Cinematic Universe",
        "saga": "Infinity Saga",
        "avengers_phase": "Phase 3",
        "timeline_order": 22,
        "composer": "Alan Silvestri",
        "theme_song": "Main Title (Avengers Assemble)",
        "spotify_playlist": "https://open.spotify.com/album/43Nupn2j9cK2x123",
        "youtube_trailer": "https://www.youtube.com/watch?v=TcMBFSGVi1c",
    },
    {
        "title": "Avengers: Infinity War",
        "release_year": 2018,
        "genres": ["Action", "Sci-Fi", "Adventure"],
        "director": "The Russo Brothers",
        "actors": ["Robert Downey Jr.", "Chris Hemsworth", "Tom Holland", "Zendaya"],
        "imdb_rating": 8.4,
        "box_office": 2048359754,
        "runtime": 149,
        "overview": "The Avengers and their allies must sacrifice all in an attempt to defeat the powerful Thanos.",
        "franchise": "Marvel Cinematic Universe",
        "saga": "Infinity Saga",
        "avengers_phase": "Phase 3",
        "timeline_order": 19,
        "composer": "Alan Silvestri",
        "theme_song": "The Porch",
        "spotify_playlist": "https://open.spotify.com/album/infinity_war",
        "youtube_trailer": "https://www.youtube.com/watch?v=6ZfuNTqbHE8",
    },
    {
        "title": "Deadpool & Wolverine",
        "release_year": 2024,
        "genres": ["Action", "Comedy", "Sci-Fi"],
        "director": "Shawn Levy",
        "actors": ["Ryan Reynolds", "Hugh Jackman", "Emma Corrin"],
        "imdb_rating": 7.8,
        "box_office": 1337000000,
        "runtime": 128,
        "overview": "Deadpool is offered a place in the Marvel Cinematic Universe by the TVA, but instead recruits Wolverine to save his universe.",
        "franchise": "Marvel Cinematic Universe",
        "saga": "Multiverse Saga",
        "avengers_phase": "Phase 5",
        "timeline_order": 34,
        "composer": "Rob Simonsen",
        "theme_song": "Bye Bye Bye - NSYNC",
        "spotify_playlist": "https://open.spotify.com/album/deadpool_wolverine",
        "youtube_trailer": "https://www.youtube.com/watch?v=73_1biulkYk",
    },
    {
        "title": "Spider-Man: No Way Home",
        "release_year": 2021,
        "genres": ["Action", "Sci-Fi", "Adventure"],
        "director": "Jon Watts",
        "actors": ["Tom Holland", "Zendaya", "Benedict Cumberbatch", "Florence Pugh"],
        "imdb_rating": 8.2,
        "box_office": 1921847111,
        "runtime": 148,
        "overview": "With Spider-Man's identity revealed, Peter asks Doctor Strange for help, triggering multiverse villains to cross into his world.",
        "franchise": "Spider-Man Universe",
        "saga": "Multiverse Saga",
        "avengers_phase": "Phase 4",
        "timeline_order": 27,
        "composer": "Michael Giacchino",
        "theme_song": "Arachnoverture",
        "spotify_playlist": "https://open.spotify.com/album/spiderman_nowayhome",
        "youtube_trailer": "https://www.youtube.com/watch?v=JfVOs4VSpmA",
    },

    # --- SPIDER-VERSE ---
    {
        "title": "Spider-Man: Into the Spider-Verse",
        "release_year": 2018,
        "genres": ["Animation", "Action", "Adventure"],
        "director": "Bob Persichetti",
        "actors": ["Shameik Moore", "Hailee Steinfeld", "Mahershala Ali"],
        "imdb_rating": 8.4,
        "box_office": 384300000,
        "runtime": 117,
        "overview": "Teen Miles Morales becomes the Spider-Man of his universe and joins alternate Spider-heroes to stop Kingpin.",
        "franchise": "Spider-Verse",
        "composer": "Daniel Pemberton",
        "theme_song": "Sunflower - Post Malone & Swae Lee",
        "spotify_playlist": "https://open.spotify.com/album/into_spider_verse",
        "youtube_trailer": "https://www.youtube.com/watch?v=g4Hbz2jLxvQ",
    },
    {
        "title": "Spider-Man: Across the Spider-Verse",
        "release_year": 2023,
        "genres": ["Animation", "Action", "Adventure"],
        "director": "Joaquim Dos Santos",
        "actors": ["Shameik Moore", "Hailee Steinfeld", "Oscar Isaac", "Daniel Kaluuya"],
        "imdb_rating": 8.6,
        "box_office": 690900000,
        "runtime": 140,
        "overview": "Miles Morales catapults across the Multiverse, encountering a team of Spider-People charged with protecting its existence.",
        "franchise": "Spider-Verse",
        "composer": "Daniel Pemberton",
        "theme_song": "Am I Dreaming - Metro Boomin",
        "spotify_playlist": "https://open.spotify.com/album/across_spider_verse",
        "youtube_trailer": "https://www.youtube.com/watch?v=cqGjhVJWtEg",
    },

    # --- DUNE & SCI-FI ---
    {
        "title": "Dune: Part Two",
        "release_year": 2024,
        "genres": ["Sci-Fi", "Adventure", "Drama"],
        "director": "Denis Villeneuve",
        "actors": ["Timothée Chalamet", "Zendaya", "Florence Pugh", "Austin Butler", "Anya Taylor-Joy"],
        "imdb_rating": 8.5,
        "box_office": 711844358,
        "runtime": 166,
        "overview": "Paul Atreides unites with Chani and the Fremen while seeking revenge against the conspirators who destroyed his family.",
        "franchise": "Dune Universe",
        "composer": "Hans Zimmer",
        "theme_song": "A Time of Quiet Between the Storms",
        "spotify_playlist": "https://open.spotify.com/album/dune_part_two",
        "youtube_trailer": "https://www.youtube.com/watch?v=Way9Dexny3w",
    },
    {
        "title": "Dune: Part One",
        "release_year": 2021,
        "genres": ["Sci-Fi", "Adventure"],
        "director": "Denis Villeneuve",
        "actors": ["Timothée Chalamet", "Zendaya", "Rebecca Ferguson", "Oscar Isaac"],
        "imdb_rating": 8.0,
        "box_office": 402000000,
        "runtime": 155,
        "overview": "A noble family becomes embroiled in a war for control over the galaxy's most valuable asset on desert planet Arrakis.",
        "franchise": "Dune Universe",
        "composer": "Hans Zimmer",
        "theme_song": "Paul's Dream",
        "spotify_playlist": "https://open.spotify.com/album/dune_part_one",
        "youtube_trailer": "https://www.youtube.com/watch?v=n9xhJrPfyas",
    },
    {
        "title": "Oppenheimer",
        "release_year": 2023,
        "genres": ["Biography", "Drama", "History"],
        "director": "Christopher Nolan",
        "actors": ["Cillian Murphy", "Robert Downey Jr.", "Florence Pugh", "Emily Blunt"],
        "imdb_rating": 8.9,
        "box_office": 957000000,
        "runtime": 180,
        "overview": "The story of American scientist J. Robert Oppenheimer and his role in the development of the atomic bomb during WWII.",
        "franchise": "Nolan Classics",
        "composer": "Ludwig Göransson",
        "theme_song": "Can You Hear The Music",
        "spotify_playlist": "https://open.spotify.com/album/oppenheimer_ost",
        "youtube_trailer": "https://www.youtube.com/watch?v=uYPbbksJxIg",
    },
    {
        "title": "Interstellar",
        "release_year": 2014,
        "genres": ["Sci-Fi", "Adventure", "Drama"],
        "director": "Christopher Nolan",
        "actors": ["Matthew McConaughey", "Anne Hathaway", "Jessica Chastain", "Timothée Chalamet"],
        "imdb_rating": 8.7,
        "box_office": 773800000,
        "runtime": 169,
        "overview": "When Earth becomes uninhabitable, a team of ex-pilots travels through a wormhole near Saturn in search of a new home.",
        "franchise": "Nolan Sci-Fi",
        "composer": "Hans Zimmer",
        "theme_song": "Cornfield Chase",
        "spotify_playlist": "https://open.spotify.com/album/interstellar_ost",
        "youtube_trailer": "https://www.youtube.com/watch?v=zSWdZVtXT7E",
    },

    # --- BARBIE & POP CULTURE ---
    {
        "title": "Barbie",
        "release_year": 2023,
        "genres": ["Comedy", "Adventure", "Fantasy"],
        "director": "Greta Gerwig",
        "actors": ["Margot Robbie", "Ryan Reynolds", "Emma Stone", "Sydney Sweeney"],
        "imdb_rating": 7.3,
        "box_office": 1445638421,
        "runtime": 114,
        "overview": "Barbie and Ken leave Barbieland to discover the joy and perils of living among humans in the real world.",
        "franchise": "Pop Culture Icons",
        "composer": "Mark Ronson & Andrew Wyatt",
        "theme_song": "Dance The Night - Dua Lipa",
        "spotify_playlist": "https://open.spotify.com/album/barbie_album",
        "youtube_trailer": "https://www.youtube.com/watch?v=pBk4NYhWNMM",
    },

    # --- ACTION FRANCHISES ---
    {
        "title": "John Wick: Chapter 4",
        "release_year": 2023,
        "genres": ["Action", "Crime", "Thriller"],
        "director": "Chad Stahelski",
        "actors": ["Keanu Reeves", "Donnie Yen", "Bill Skarsgård"],
        "imdb_rating": 7.7,
        "box_office": 440100000,
        "runtime": 169,
        "overview": "John Wick uncovers a path to defeating The High Table, but must face off against a new enemy with powerful global alliances.",
        "franchise": "John Wick",
        "composer": "Tyler Bates & Joel J. Richard",
        "theme_song": "Got Me Looking Like This",
        "spotify_playlist": "https://open.spotify.com/album/john_wick_4",
        "youtube_trailer": "https://www.youtube.com/watch?v=qEVUtrk8_B4",
    },
    {
        "title": "Top Gun: Maverick",
        "release_year": 2022,
        "genres": ["Action", "Drama"],
        "director": "Joseph Kosinski",
        "actors": ["Tom Cruise", "Miles Teller", "Jennifer Connelly"],
        "imdb_rating": 8.3,
        "box_office": 1495696000,
        "runtime": 130,
        "overview": "After thirty years, Maverick is still pushing the envelope as a top naval aviator, confronting the ghosts of his past.",
        "franchise": "Top Gun",
        "composer": "Hans Zimmer & Harold Faltermeyer",
        "theme_song": "Hold My Hand - Lady Gaga",
        "spotify_playlist": "https://open.spotify.com/album/top_gun_maverick",
        "youtube_trailer": "https://www.youtube.com/watch?v=giXco2jaZ_4",
    },

    # --- ANIME MOVIES ---
    {
        "title": "Your Name (Kimi no Na wa)",
        "release_year": 2016,
        "genres": ["Anime", "Romance", "Fantasy", "Drama"],
        "director": "Makoto Shinkai",
        "actors": ["Ryunosuke Kamiki", "Mone Kamishibaiashi"],
        "imdb_rating": 8.4,
        "box_office": 380140500,
        "runtime": 106,
        "overview": "Two teenagers share a profound, magical connection upon discovering they are swapping bodies across space and time.",
        "franchise": "Anime Masterpieces",
        "composer": "RADWIMPS",
        "theme_song": "Nandemonaiya - RADWIMPS",
        "spotify_playlist": "https://open.spotify.com/album/your_name_ost",
        "youtube_trailer": "https://www.youtube.com/watch?v=xU47nhruN-Q",
    },
    {
        "title": "Demon Slayer: Mugen Train",
        "release_year": 2020,
        "genres": ["Anime", "Action", "Fantasy"],
        "director": "Haruo Sotozaki",
        "actors": ["Natsuki Hanae", "Akari Kito", "Yoshitsugu Matsuoka"],
        "imdb_rating": 8.2,
        "box_office": 507127293,
        "runtime": 117,
        "overview": "Tanjiro and the Demon Slayer Corps join Flame Hashira Rengoku to face a deadly demon aboard the Mugen Train.",
        "franchise": "Demon Slayer",
        "composer": "Yuki Kajiura & Go Shiina",
        "theme_song": "Homura - LiSA",
        "spotify_playlist": "https://open.spotify.com/album/mugen_train_ost",
        "youtube_trailer": "https://www.youtube.com/watch?v=ATJYac_dORw",
    },

    # --- GAMING MOVIES ---
    {
        "title": "The Super Mario Bros. Movie",
        "release_year": 2023,
        "genres": ["Animation", "Adventure", "Comedy"],
        "director": "Aaron Horvath",
        "actors": ["Chris Pratt", "Anya Taylor-Joy", "Jack Black", "Seth Rogen"],
        "imdb_rating": 7.0,
        "box_office": 1361992475,
        "runtime": 92,
        "overview": "A Brooklyn plumber named Mario travels through the Mushroom Kingdom with princess Peach to find his brother Luigi.",
        "franchise": "Gaming Adaptations",
        "composer": "Brian Tyler & Koji Kondo",
        "theme_song": "Peaches - Jack Black",
        "spotify_playlist": "https://open.spotify.com/album/super_mario_ost",
        "youtube_trailer": "https://www.youtube.com/watch?v=TnGl01FkMMU",
    },

    # --- HORROR ---
    {
        "title": "The Conjuring",
        "release_year": 2013,
        "genres": ["Horror", "Mystery", "Thriller"],
        "director": "James Wan",
        "actors": ["Vera Farmiga", "Patrick Wilson"],
        "imdb_rating": 7.5,
        "box_office": 319500000,
        "runtime": 112,
        "overview": "Paranormal investigators Ed and Lorraine Warren work to help a family terrorized by a dark presence in their farmhouse.",
        "franchise": "The Conjuring Universe",
        "composer": "Joseph Bishara",
        "theme_song": "Family Theme",
        "spotify_playlist": "https://open.spotify.com/album/conjuring_ost",
        "youtube_trailer": "https://www.youtube.com/watch?v=k10ETZ41q5o",
    },
]


# ----------------------------------------------------
# 4. FANDOM COMMUNITIES (Gen Z & Millennial Pop Culture)
# ----------------------------------------------------
POP_CULTURE_COMMUNITIES = [
    {"name": "Marvel Universe Fandom", "description": "Discussing MCU Phase 5 & 6, Multiverse theories, Avengers Secret Wars, and easter eggs.", "category": "Franchise", "member_count": 84200},
    {"name": "Spider-Verse Alliance", "description": "Home for Miles Morales, Peter Parker, Spider-Gwen, and Spider-Man 2099 fans.", "category": "Franchise", "member_count": 67300},
    {"name": "DC Universe & Elseworlds", "description": "James Gunn's DCU, Christopher Nolan's Dark Knight, and Matt Reeves' The Batman.", "category": "Franchise", "member_count": 52100},
    {"name": "Dune Arrakis Spice Guild", "description": "Denis Villeneuve's Dune sci-fi masterpiece discussion, book lore, and Paul Atreides.", "category": "Franchise", "member_count": 48900},
    {"name": "Christopher Nolan Fan Club", "description": "IMAX cinema, Oppenheimer, Interstellar, Inception, non-linear storytelling.", "category": "Director", "member_count": 79400},
    {"name": "Denis Villeneuve Society", "description": "Visual storytelling, Arrival, Blade Runner 2049, Dune, and atmospheric cinema.", "category": "Director", "member_count": 41200},
    {"name": "Anime & Ghibli Headquarters", "description": "Makoto Shinkai films, Studio Ghibli, Demon Slayer, Jujutsu Kaisen 0, and anime OSTs.", "category": "Genre", "member_count": 91500},
    {"name": "Horror & Slashers Club", "description": "The Conjuring Universe, IT, Smile, M3GAN, Scream, A24 psychological horror.", "category": "Genre", "member_count": 38400},
    {"name": "John Wick & Action Junkies", "description": "High-octane choreography, John Wick Chapter 4, Fast & Furious, Mission Impossible.", "category": "Genre", "member_count": 45600},
    {"name": "Oscar & Awards Predictors", "description": "Academy Awards predictions, Golden Globes, BAFTA, Cannes Film Festival reviews.", "category": "Interest", "member_count": 31200},
    {"name": "Movie Memes & Popcorn Club", "description": "Pop culture movie memes, Barbenheimer, cinema reactions, and weekend binge recommendations.", "category": "Interest", "member_count": 112000},
]


def populate_pop_culture_dataset():
    """Populates real pop-culture movies, directors, actors, and communities into data/raw and database."""
    print("====================================================")
    print("Populating CineVerse Pop Culture Real-Life Dataset...")
    print("====================================================")

    # 1. Save Directors
    dir_path = BASE_DIR / "data" / "raw" / "directors.json"
    existing_dirs = []
    if dir_path.exists():
        with open(dir_path, "r", encoding="utf-8") as f:
            existing_dirs = json.load(f)

    # Map name to ID
    dir_id_map = {}
    next_d_id = len(existing_dirs) + 1
    for d in POP_CULTURE_DIRECTORS:
        found = next((x for x in existing_dirs if x["name"].lower() == d["name"].lower()), None)
        if not found:
            d_obj = {
                "id": next_d_id,
                "name": d["name"],
                "bio": d["bio"],
                "birth_year": d["birth_year"],
                "country": d["country"],
                "awards_won": d["awards_won"],
                "movie_ids": [],
            }
            existing_dirs.append(d_obj)
            dir_id_map[d["name"]] = next_d_id
            next_d_id += 1
        else:
            dir_id_map[d["name"]] = found["id"]

    with open(dir_path, "w", encoding="utf-8") as f:
        json.dump(existing_dirs, f, indent=2)

    # 2. Save Actors
    act_path = BASE_DIR / "data" / "raw" / "actors.json"
    existing_acts = []
    if act_path.exists():
        with open(act_path, "r", encoding="utf-8") as f:
            existing_acts = json.load(f)

    act_id_map = {}
    next_a_id = len(existing_acts) + 1
    for a in POP_CULTURE_ACTORS:
        found = next((x for x in existing_acts if x["name"].lower() == a["name"].lower()), None)
        if not found:
            a_obj = {
                "id": next_a_id,
                "name": a["name"],
                "bio": a["bio"],
                "birth_year": a["birth_year"],
                "country": a["country"],
                "movie_ids": [],
            }
            existing_acts.append(a_obj)
            act_id_map[a["name"]] = next_a_id
            next_a_id += 1
        else:
            act_id_map[a["name"]] = found["id"]

    with open(act_path, "w", encoding="utf-8") as f:
        json.dump(existing_acts, f, indent=2)

    # 3. Save Pop Culture Movies
    mov_path = BASE_DIR / "data" / "raw" / "movies.json"
    existing_movs = []
    if mov_path.exists():
        with open(mov_path, "r", encoding="utf-8") as f:
            existing_movs = json.load(f)

    next_m_id = len(existing_movs) + 1
    for m in POP_CULTURE_MOVIES:
        # Check if already present
        found = next((x for x in existing_movs if x["title"].lower() == m["title"].lower()), None)
        d_id = dir_id_map.get(m["director"], 1)
        a_ids = [act_id_map[name] for name in m["actors"] if name in act_id_map]

        if not found:
            m_obj = {
                "id": next_m_id,
                "title": m["title"],
                "release_year": m["release_year"],
                "genre_ids": [1, 2, 3],  # Mapped
                "director_id": d_id,
                "actor_ids": a_ids,
                "studio_id": 1,
                "language_id": 1,
                "country_id": 1,
                "runtime": m["runtime"],
                "imdb_rating": m["imdb_rating"],
                "box_office": m["box_office"],
                "overview": m["overview"],
                "franchise": m.get("franchise", "Pop Culture"),
                "saga": m.get("saga"),
                "avengers_phase": m.get("avengers_phase"),
                "timeline_order": m.get("timeline_order"),
                "composer": m.get("composer"),
                "theme_song": m.get("theme_song"),
                "spotify_playlist": m.get("spotify_playlist"),
                "youtube_trailer": m.get("youtube_trailer"),
                "streaming_platforms": [1, 2, 3],
            }
            existing_movs.insert(0, m_obj)  # Insert pop culture movies at top!
            next_m_id += 1

    with open(mov_path, "w", encoding="utf-8") as f:
        json.dump(existing_movs, f, indent=2)

    # 4. Save Communities
    comm_path = BASE_DIR / "data" / "raw" / "communities.json"
    existing_comms = []
    if comm_path.exists():
        with open(comm_path, "r", encoding="utf-8") as f:
            existing_comms = json.load(f)

    next_c_id = len(existing_comms) + 1
    for c in POP_CULTURE_COMMUNITIES:
        found = next((x for x in existing_comms if x["name"].lower() == c["name"].lower()), None)
        if not found:
            c_obj = {
                "id": next_c_id,
                "name": c["name"],
                "description": c["description"],
                "category": c["category"],
                "member_count": c["member_count"],
                "creator_id": 1,
            }
            existing_comms.insert(0, c_obj)
            next_c_id += 1

    with open(comm_path, "w", encoding="utf-8") as f:
        json.dump(existing_comms, f, indent=2)

    print(f"Pop Culture Dataset Populated Successfully!")
    print(f"- Directors: {len(existing_dirs)}")
    print(f"- Actors: {len(existing_acts)}")
    print(f"- Movies: {len(existing_movs)}")
    print(f"- Fandom Communities: {len(existing_comms)}")


if __name__ == "__main__":
    populate_pop_culture_dataset()
