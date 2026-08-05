"""Generator script for supporting lookup datasets.

Generates:
- genres.json (30 records)
- countries.json (80 records)
- languages.json (25 records)
- studios.json (300 records)
- streaming_platforms.json (15 records)
- awards.json (100 records)
"""

import json
import random
import sys
from pathlib import Path
from typing import Any, Dict, List

# Add workspace root to sys.path to allow config imports
BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))

from config.dataset_config import (
    NUM_AWARDS,
    NUM_COUNTRIES,
    NUM_GENRES,
    NUM_LANGUAGES,
    NUM_STREAMING_PLATFORMS,
    NUM_STUDIOS,
    RANDOM_SEED,
    RAW_DATA_DIR,
)


def save_json(data: List[Dict[str, Any]], filename: str) -> Path:
    """Ensures raw data directory exists and writes formatted JSON data."""
    RAW_DATA_DIR.mkdir(parents=True, exist_ok=True)
    filepath = RAW_DATA_DIR / filename
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    return filepath


def generate_genres() -> List[Dict[str, Any]]:
    """Generates genre records."""
    random.seed(RANDOM_SEED)
    genre_names = [
        "Sci-Fi", "Action", "Drama", "Comedy", "Thriller", "Romance", "Horror",
        "Animation", "Adventure", "Mystery", "Crime", "Fantasy", "Family",
        "History", "War", "Western", "Music", "Musical", "Documentary", "Sport",
        "Biography", "Superhero", "Noir", "Cyberpunk", "Post-Apocalyptic",
        "Supernatural", "Psychological", "Slasher", "Kaiju", "Space Opera"
    ]
    
    descriptions = {
        "Sci-Fi": "Futuristic concepts, space exploration, and advanced technology.",
        "Action": "High-energy sequences, physical stunts, and intense conflict.",
        "Drama": "Realistic characters in emotional and narrative-driven conflicts.",
        "Comedy": "Humorous narratives designed to entertain and amuse.",
        "Thriller": "Suspenseful, tension-filled storytelling and mystery.",
        "Romance": "Stories focusing on romantic relationships and passion.",
        "Horror": "Intended to provoke fear, shock, and dread.",
        "Animation": "Computer-generated or traditional hand-drawn animated visual art.",
        "Adventure": "Exciting journeys, quests, and exploration in unknown lands.",
        "Mystery": "Solving puzzles, secrets, or investigating crimes.",
        "Crime": "Focusing on criminal activities, syndicates, and law enforcement.",
        "Fantasy": "Magical worlds, mythical creatures, and epic quests.",
        "Family": "Wholesome entertainment suitable for audiences of all ages.",
        "History": "Dramatizations of historical events and eras.",
        "War": "Military conflicts, warfare survival, and battle strategy.",
        "Western": "Frontier stories set in the 19th-century American West.",
        "Music": "Films centered on musical themes, musicians, and performances.",
        "Musical": "Narratives driven by integrated song and dance numbers.",
        "Documentary": "Non-fictional educational and observational real-world films.",
        "Sport": "Athletic competitions, sportsmanship, and victorious journeys.",
        "Biography": "Biographical accounts of notable real-life historical figures.",
        "Superhero": "Heroic figures possessing extraordinary powers battling villains.",
        "Noir": "Cynical, crime-driven narratives featuring stark shadows and moral ambiguity.",
        "Cyberpunk": "High tech and low life, dystopian digital futures.",
        "Post-Apocalyptic": "Life following catastrophic global societal collapse.",
        "Supernatural": "Paranormal entities, ghosts, and otherworldly occurrences.",
        "Psychological": "Mental state explorations, perception twists, and mind games.",
        "Slasher": "Subgenre featuring serial antagonists targeting groups.",
        "Kaiju": "Giant monster battles and city-scale catastrophes.",
        "Space Opera": "Epic interstellar conflicts, planetary empires, and adventure."
    }

    genres = []
    for i in range(1, NUM_GENRES + 1):
        name = genre_names[i - 1]
        genres.append({
            "id": i,
            "name": name,
            "description": descriptions.get(name, f"Speculative narrative films within {name}.")
        })

    filepath = save_json(genres, "genres.json")
    print(f"Generating Genres...\n[====================] 100%\n{len(genres)} Genres Generated\nSaved to {filepath.relative_to(BASE_DIR)}\n")
    return genres


def generate_countries() -> List[Dict[str, Any]]:
    """Generates country records."""
    random.seed(RANDOM_SEED)
    country_data = [
        ("United States", "USA"), ("United Kingdom", "GBR"), ("France", "FRA"),
        ("Japan", "JPN"), ("South Korea", "KOR"), ("Canada", "CAN"),
        ("Germany", "DEU"), ("India", "IND"), ("Italy", "ITA"), ("Australia", "AUS"),
        ("Spain", "ESP"), ("Mexico", "MEX"), ("Brazil", "BRA"), ("China", "CHN"),
        ("Sweden", "SWE"), ("Denmark", "DNK"), ("Ireland", "IRL"), ("New Zealand", "NZL"),
        ("Netherlands", "NLD"), ("Norway", "NOR"), ("Poland", "POL"), ("Russia", "RUS"),
        ("Argentina", "ARG"), ("Austria", "AUT"), ("Belgium", "BEL"), ("Czech Republic", "CZE"),
        ("Greece", "GRC"), ("Hungary", "HUN"), ("Israel", "ISR"), ("South Africa", "ZAF"),
        ("Turkey", "TUR"), ("Egypt", "EGY"), ("Nigeria", "NGA"), ("Iran", "IRN"),
        ("Colombia", "COL"), ("Chile", "CHL"), ("Indonesia", "IDN"), ("Philippines", "PHL"),
        ("Thailand", "THA"), ("Vietnam", "VNM"), ("Portugal", "PRT"), ("Switzerland", "CHE"),
        ("Finland", "FIN"), ("Ukraine", "UKR"), ("Romania", "ROU"), ("Singapore", "SGP"),
        ("Malaysia", "MYS"), ("Croatia", "HRV"), ("Serbia", "SRB"), ("Iceland", "ISL"),
        ("Morocco", "MAR"), ("Tunisia", "TUN"), ("Kenya", "KEN"), ("Ghana", "GHA"),
        ("Jamaica", "JAM"), ("Peru", "PER"), ("Uruguay", "URY"), ("Slovakia", "SVK"),
        ("Slovenia", "SVN"), ("Estonia", "EST"), ("Latvia", "LVA"), ("Lithuania", "LTU"),
        ("Luxembourg", "LUX"), ("Cyprus", "CYP"), ("Malta", "MLT"), ("Georgia", "GEO"),
        ("Armenia", "ARM"), ("United Arab Emirates", "ARE"), ("Saudi Arabia", "SAU"),
        ("Qatar", "QAT"), ("Kuwait", "KWT"), ("Kazakhstan", "KAZ"), ("Uzbekistan", "UZB"),
        ("Mongolia", "MNG"), ("Fiji", "FJI"), ("Nepal", "NPL"), ("Sri Lanka", "LKA"),
        ("Bangladesh", "BGD"), ("Algeria", "DZA"), ("Costa Rica", "CRI")
    ]

    countries = []
    for i in range(1, NUM_COUNTRIES + 1):
        name, code = country_data[(i - 1) % len(country_data)]
        countries.append({
            "id": i,
            "name": name,
            "code": code
        })

    filepath = save_json(countries, "countries.json")
    print(f"Generating Countries...\n[====================] 100%\n{len(countries)} Countries Generated\nSaved to {filepath.relative_to(BASE_DIR)}\n")
    return countries


def generate_languages() -> List[Dict[str, Any]]:
    """Generates language records."""
    random.seed(RANDOM_SEED)
    lang_data = [
        ("English", "en"), ("Japanese", "ja"), ("French", "fr"), ("Korean", "ko"),
        ("Spanish", "es"), ("German", "de"), ("Mandarin", "zh"), ("Italian", "it"),
        ("Hindi", "hi"), ("Cantonese", "yue"), ("Russian", "ru"), ("Swedish", "sv"),
        ("Portuguese", "pt"), ("Danish", "da"), ("Polish", "pl"), ("Dutch", "nl"),
        ("Tagalog", "tl"), ("Arabic", "ar"), ("Turkish", "tr"), ("Persian", "fa"),
        ("Norwegian", "no"), ("Finnish", "fi"), ("Thai", "th"), ("Vietnamese", "vi"),
        ("Greek", "el")
    ]

    languages = []
    for i in range(1, NUM_LANGUAGES + 1):
        name, code = lang_data[i - 1]
        languages.append({
            "id": i,
            "name": name,
            "code": code
        })

    filepath = save_json(languages, "languages.json")
    print(f"Generating Languages...\n[====================] 100%\n{len(languages)} Languages Generated\nSaved to {filepath.relative_to(BASE_DIR)}\n")
    return languages


def generate_studios() -> List[Dict[str, Any]]:
    """Generates studio records."""
    random.seed(RANDOM_SEED)
    famous_studios = [
        ("Warner Bros. Pictures", "Burbank, California"),
        ("Universal Pictures", "Universal City, California"),
        ("Paramount Pictures", "Los Angeles, California"),
        ("Walt Disney Pictures", "Burbank, California"),
        ("20th Century Studios", "Los Angeles, California"),
        ("Sony Pictures Releasing", "Culver City, California"),
        ("Lionsgate Films", "Santa Monica, California"),
        ("A24", "New York City, New York"),
        ("Legendary Entertainment", "Burbank, California"),
        ("Blumhouse Productions", "Los Angeles, California"),
        ("Studio Ghibli", "Koganei, Tokyo"),
        ("Focus Features", "New York City, New York"),
        ("NEON", "New York City, New York"),
        ("Miramax", "Los Angeles, California"),
        ("Metro-Goldwyn-Mayer", "Beverly Hills, California"),
        ("Toho Studios", "Tokyo, Japan"),
        ("CJ Entertainment", "Seoul, South Korea"),
        ("Canal+", "Issy-les-Moulineaux, France"),
        ("Gaumont Film Company", "Neuilly-sur-Seine, France"),
        ("BFI Film Fund", "London, United Kingdom")
    ]
    
    cities = ["Los Angeles", "New York", "London", "Tokyo", "Seoul", "Paris", "Berlin", "Toronto", "Sydney", "Mumbai"]
    prefixes = ["Apex", "Starlight", "Cine", "Horizon", "Mirage", "Vanguard", "Titan", "Solar", "Silver Screen", "Nova"]
    suffixes = ["Pictures", "Studios", "Entertainment", "Productions", "Films", "Media", "Interactive", "Group"]

    studios = []
    for i in range(1, NUM_STUDIOS + 1):
        if i <= len(famous_studios):
            name, hq = famous_studios[i - 1]
        else:
            p = prefixes[(i - 1) % len(prefixes)]
            s = suffixes[(i // len(prefixes)) % len(suffixes)]
            city = cities[(i - 1) % len(cities)]
            name = f"{p} {s} #{i}"
            hq = f"{city}"
        
        studios.append({
            "id": i,
            "name": name,
            "headquarters": hq
        })

    filepath = save_json(studios, "studios.json")
    print(f"Generating Studios...\n[====================] 100%\n{len(studios)} Studios Generated\nSaved to {filepath.relative_to(BASE_DIR)}\n")
    return studios


def generate_streaming_platforms() -> List[Dict[str, Any]]:
    """Generates streaming platform records."""
    random.seed(RANDOM_SEED)
    platforms_data = [
        ("Netflix", "https://www.netflix.com"),
        ("Amazon Prime Video", "https://www.primevideo.com"),
        ("Disney+", "https://www.disneyplus.com"),
        ("Apple TV+", "https://tv.apple.com"),
        ("HBO Max", "https://www.max.com"),
        ("Hulu", "https://www.hulu.com"),
        ("Criterion Channel", "https://www.criterionchannel.com"),
        ("Paramount+", "https://www.paramountplus.com"),
        ("Peacock", "https://www.peacocktv.com"),
        ("MUBI", "https://mubi.com"),
        ("Tubi", "https://tubitv.com"),
        ("Pluto TV", "https://pluto.tv"),
        ("Shudder", "https://www.shudder.com"),
        ("Kanopy", "https://www.kanopy.com"),
        ("Vudu", "https://www.vudu.com")
    ]

    platforms = []
    for i in range(1, NUM_STREAMING_PLATFORMS + 1):
        name, url = platforms_data[i - 1]
        platforms.append({
            "id": i,
            "name": name,
            "website_url": url
        })

    filepath = save_json(platforms, "streaming_platforms.json")
    print(f"Generating Streaming Platforms...\n[====================] 100%\n{len(platforms)} Streaming Platforms Generated\nSaved to {filepath.relative_to(BASE_DIR)}\n")
    return platforms


def generate_awards() -> List[Dict[str, Any]]:
    """Generates award records."""
    random.seed(RANDOM_SEED)
    award_types = [
        ("Academy Award for Best Picture", "Best Picture"),
        ("Palme d'Or", "Best Film"),
        ("Golden Globe Award for Best Motion Picture - Drama", "Best Picture"),
        ("BAFTA Award for Best Film", "Best Picture"),
        ("Venice Golden Lion", "Best Film"),
        ("Berlin Golden Bear", "Best Film"),
        ("Academy Award for Best Director", "Best Director"),
        ("Academy Award for Best Actor", "Best Actor"),
        ("Academy Award for Best Actress", "Best Actress"),
        ("Academy Award for Best Original Screenplay", "Best Screenplay"),
        ("Critics' Choice Movie Award for Best Picture", "Best Picture"),
        ("Sundance Grand Jury Prize", "Indie Cinema"),
        ("Screen Actors Guild Award for Outstanding Ensemble", "Best Cast"),
        ("Academy Award for Best Visual Effects", "Best Visual Effects"),
        ("Cannes Best Director Award", "Best Director"),
        ("Japan Academy Film Prize for Picture of the Year", "Best Picture"),
        ("Blue Dragon Film Award for Best Film", "Best Picture"),
        ("Saturn Award for Best Science Fiction Film", "Best Genre Film"),
        ("Gotham Independent Film Award", "Independent Cinema"),
        ("Independent Spirit Award for Best Feature", "Best Feature")
    ]

    awards = []
    for i in range(1, NUM_AWARDS + 1):
        title, category = award_types[(i - 1) % len(award_types)]
        year = 2025 - ((i - 1) // len(award_types))
        awards.append({
            "id": i,
            "name": f"{title} ({year})",
            "category": category,
            "year": year
        })

    filepath = save_json(awards, "awards.json")
    print(f"Generating Awards...\n[====================] 100%\n{len(awards)} Awards Generated\nSaved to {filepath.relative_to(BASE_DIR)}\n")
    return awards


if __name__ == "__main__":
    generate_genres()
    generate_countries()
    generate_languages()
    generate_studios()
    generate_streaming_platforms()
    generate_awards()
