"""Unit tests for UserSearchModule and User query filtering."""

import unittest
from src.models.user import User
from src.search.user_search import UserSearchModule
from src.search.filters import UserFilter


class TestUserSearch(unittest.TestCase):
    """Test suite covering user search functionality."""

    def setUp(self):
        """Sets up test dataset of User instances."""
        self.user1 = User(
            id=1,
            username="tony_stark",
            full_name="Tony Stark",
            age=34,
            country="USA",
            favorite_genres=["Sci-Fi", "Action"],
            social_score=150,
        )
        self.user2 = User(
            id=2,
            username="steve_rogers",
            full_name="Steve Rogers",
            age=100,
            country="USA",
            favorite_genres=["Action", "History"],
            social_score=120,
        )
        self.user3 = User(
            id=3,
            username="bruce_banner",
            full_name="Bruce Banner",
            age=40,
            country="Germany",
            favorite_genres=["Sci-Fi", "Drama"],
            social_score=90,
        )
        self.users = [self.user1, self.user2, self.user3]

    def test_user_search_by_username_and_name(self):
        """Tests searching user by handle or display name."""
        module = UserSearchModule(self.users)

        results = module.search("tony")
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0].username, "tony_stark")

        results_fullname = module.search("Banner")
        self.assertEqual(len(results_fullname), 1)
        self.assertEqual(results_fullname[0].username, "bruce_banner")

    def test_user_filter_by_country_and_age(self):
        """Tests filtering users by country and age range."""
        module = UserSearchModule(self.users)

        usa_users = module.search("", filters=UserFilter(country="USA"))
        self.assertEqual(len(usa_users), 2)

        young_users = module.search("", filters=UserFilter(max_age=50))
        self.assertEqual(len(young_users), 2)


if __name__ == "__main__":
    unittest.main()
