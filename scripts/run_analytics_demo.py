"""Demonstration runner script for Phase 10 Analytics & Business Intelligence Dashboard."""

from src.models.user import User
from src.models.movie import Movie
from src.models.community import Community
from src.models.rating import Rating
from src.models.review import Review
from src.analytics.analytics_engine import AnalyticsEngine
from src.analytics.dashboard import Dashboard

def main():
    print("=" * 60)
    print("      CineVerse BI & Analytics Dashboard Initialization")
    print("=" * 60)

    # Instantiate mock dataset for demonstration
    users = [
        User(
            id=i,
            username=f"user_{i}",
            full_name=f"User {i}",
            country="USA" if i % 2 == 0 else "UK",
            language="English",
            watched_movies=[f"m_{j}" for j in range(1, (i % 10) + 2)],
            ratings=[{"movie_id": f"m_{j}", "score": 4.5} for j in range(1, (i % 5) + 1)],
            reviews=[{"movie_id": f"m_{j}", "review_text": "Amazing masterpiece"} for j in range(1, (i % 3) + 1)],
            friends=[(i + 1) % 50],
        )
        for i in range(1, 5001)
    ]

    movies = [
        Movie(
            movie_id=f"m_{i}",
            title=f"Interstellar" if i == 1 else f"Movie Title {i}",
            release_year=2010 + (i % 15),
            duration_minutes=120 + (i % 30),
            synopsis="Epic cinematic journey",
            director_id="d_1",
            genre_ids=["Sci-Fi", "Drama"] if i % 2 == 0 else ["Action"],
            average_rating=4.38 if i == 1 else 3.5 + (i % 15) * 0.1,
            vote_count=2500 if i == 1 else 100 + i * 10,
        )
        for i in range(1, 10001)
    ]

    communities = [
        Community(
            community_id=f"c_{i}",
            name="Marvel Fans" if i == 1 else f"Community Group {i}",
            description="Enthusiast discussion group",
            creator_id="1",
            member_count=1250 if i == 1 else 50 + i * 5,
        )
        for i in range(1, 501)
    ]

    ratings = [
        Rating(rating_id=f"r_{i}", user_id=f"u_{i%100}", movie_id=f"m_{i%1000}", score=4.5)
        for i in range(1, 10001)
    ]

    reviews = [
        Review(review_id=f"rev_{i}", user_id=f"u_{i%100}", movie_id=f"m_{i%1000}", review_text="Loved the acting and direction!")
        for i in range(1, 5001)
    ]

    # Initialize Analytics Engine
    engine = AnalyticsEngine(
        users=users,
        movies=movies,
        communities=communities,
        ratings=ratings,
        reviews=reviews,
    )

    # Compute metrics & generate dashboard, reports, and charts
    res = engine.generate_dashboard_reports_and_charts()

    # Render BI Dashboard
    dashboard = Dashboard(engine)
    dashboard.render()

    print(f"\n[OK] Execution completed in {res['execution_time_seconds']:.4f} seconds!")
    print(f"Reports generated: {res['reports_count']} (Daily, Weekly, Monthly, Executive, PDF)")
    print(f"Charts generated: {res['charts_count']} (Saved in reports/charts/)")
    print(f"Audit log updated: logs/analytics.log\n")

if __name__ == "__main__":
    main()
