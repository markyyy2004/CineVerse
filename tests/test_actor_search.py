"""Unit tests for Actor and Director search modules."""

import unittest
from src.models.actor import Actor
from src.models.director import Director
from src.search.actor_search import ActorSearchModule
from src.search.director_search import DirectorSearchModule
from src.search.filters import PersonFilter


class TestActorSearch(unittest.TestCase):
    """Test suite covering actor and director search functionality."""

    def setUp(self):
        """Sets up test actors and directors."""
        self.actor1 = Actor(
            actor_id="ACT-1",
            name="Robert Downey Jr",
            birth_year=1965,
            nationality="USA",
        )
        self.actor2 = Actor(
            actor_id="ACT-2",
            name="Chris Evans",
            birth_year=1981,
            nationality="USA",
        )
        self.director1 = Director(
            director_id="DIR-1",
            name="Christopher Nolan",
            birth_year=1970,
            nationality="UK",
            signature_style="Non-linear narrative",
        )

    def test_actor_search_by_name(self):
        """Tests searching actor by name."""
        module = ActorSearchModule([self.actor1, self.actor2])
        results = module.search("Robert")
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0].name, "Robert Downey Jr")

    def test_director_search_and_filter(self):
        """Tests searching director by style and nationality filter."""
        module = DirectorSearchModule([self.director1])
        results = module.search("Nolan", filters=PersonFilter(nationality="UK"))
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0].name, "Christopher Nolan")


if __name__ == "__main__":
    unittest.main()
