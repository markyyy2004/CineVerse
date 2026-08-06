"""Unit tests for Search Filters (MovieFilter, UserFilter, PersonFilter, CommunityFilter)."""

import unittest
from src.models.movie import Movie
from src.models.community import Community
from src.search.filters import MovieFilter, CommunityFilter


class TestFilters(unittest.TestCase):
    """Test suite covering search filtering criteria."""

    def test_movie_year_and_runtime_filters(self):
        """Tests filtering movies by release year and runtime boundaries."""
        movie1 = Movie("1", "Old Short", release_year=1990, duration_minutes=80, synopsis="", director_id="D1")
        movie2 = Movie("2", "New Long", release_year=2022, duration_minutes=180, synopsis="", director_id="D1")

        f = MovieFilter(min_year=2000, min_runtime=100)
        filtered = f.apply([movie1, movie2])
        self.assertEqual(len(filtered), 1)
        self.assertEqual(filtered[0].title, "New Long")

    def test_community_member_filter(self):
        """Tests filtering communities by member count."""
        comm1 = Community("C1", "Small Group", description="Small", creator_id="U1", member_count=5)
        comm2 = Community("C2", "Large Group", description="Large", creator_id="U2", member_count=500)

        f = CommunityFilter(min_members=100)
        filtered = f.apply([comm1, comm2])
        self.assertEqual(len(filtered), 1)
        self.assertEqual(filtered[0].name, "Large Group")


if __name__ == "__main__":
    unittest.main()
