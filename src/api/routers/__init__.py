"""API Routers package export."""

from src.api.routers.health import router as health_router
from src.api.routers.auth import router as auth_router
from src.api.routers.users import router as users_router
from src.api.routers.movies import router as movies_router
from src.api.routers.actors import router as actors_router
from src.api.routers.directors import router as directors_router
from src.api.routers.genres import router as genres_router
from src.api.routers.communities import router as communities_router
from src.api.routers.recommendations import router as recommendations_router
from src.api.routers.search import router as search_router
from src.api.routers.analytics import router as analytics_router
from src.api.routers.ratings import router as ratings_router
from src.api.routers.reviews import router as reviews_router
from src.api.routers.watchlists import router as watchlists_router
from src.api.routers.friendships import router as friendships_router
from src.api.routers.mlops import router as mlops_router
from src.api.routers.moderation import router as moderation_router
from src.api.routers.admin import router as admin_router

all_routers = [
    health_router,
    auth_router,
    users_router,
    movies_router,
    actors_router,
    directors_router,
    genres_router,
    communities_router,
    recommendations_router,
    search_router,
    analytics_router,
    ratings_router,
    reviews_router,
    watchlists_router,
    friendships_router,
    mlops_router,
    moderation_router,
    admin_router,
]

