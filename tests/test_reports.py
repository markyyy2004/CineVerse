"""Unit tests for ReportGenerator."""

import unittest
import shutil
from pathlib import Path
from src.analytics.report_generator import ReportGenerator
from src.analytics.analytics_engine import AnalyticsEngine
from src.models.user import User
from src.models.movie import Movie


class TestReports(unittest.TestCase):
    """Test suite for ReportGenerator class."""

    def setUp(self):
        """Sets up temporary test output directory."""
        self.test_reports_dir = Path("tests/scratch_reports")
        self.test_reports_dir.mkdir(parents=True, exist_ok=True)
        self.generator = ReportGenerator(reports_dir=self.test_reports_dir)

        self.users = [User(id=1, username="alice")]
        self.movies = [
            Movie(
                movie_id="m1",
                title="Inception",
                release_year=2010,
                duration_minutes=148,
                synopsis="Mind-bending",
                director_id="d1",
                average_rating=4.8,
                vote_count=500,
            )
        ]
        self.engine = AnalyticsEngine(users=self.users, movies=self.movies)

    def tearDown(self):
        """Cleans up generated test report files."""
        if self.test_reports_dir.exists():
            shutil.rmtree(self.test_reports_dir, ignore_errors=True)

    def test_generate_daily_report(self):
        """Tests generation of Daily_Report.md."""
        summary = self.engine.compute_all_metrics()
        path = self.generator.generate_daily_report(summary)
        self.assertTrue(path.exists())
        with open(path, "r", encoding="utf-8") as f:
            content = f.read()
        self.assertIn("Daily Analytics Report", content)

    def test_generate_all_reports(self):
        """Tests generation of all standard reports."""
        summary = self.engine.compute_all_metrics()
        reports = self.generator.generate_all_reports(summary)
        self.assertGreaterEqual(len(reports), 4)
        for r in reports:
            self.assertTrue(r.exists())


if __name__ == "__main__":
    unittest.main()
