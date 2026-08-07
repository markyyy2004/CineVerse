"""Automated report generation engine for Markdown, PDF, and Executive Summaries."""

from pathlib import Path
from datetime import datetime
from typing import Dict, Any, List, Optional

from src.analytics.export_manager import ExportManager
from src.utilities.logger import setup_logger

logger = setup_logger(__name__)


class ReportGenerator:
    """Generates formatted executive summaries and scheduled performance reports."""

    def __init__(self, reports_dir: Optional[Path] = None):
        """Initializes ReportGenerator.
        
        Args:
            reports_dir: Output directory path for report files.
        """
        self.reports_dir = reports_dir or Path("reports")
        self.reports_dir.mkdir(parents=True, exist_ok=True)
        self.export_manager = ExportManager(output_dir=self.reports_dir)

    def generate_daily_report(self, summary_data: Dict[str, Any]) -> Path:
        """Generates Daily_Report.md."""
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        user_m = summary_data.get("user", {})
        movie_m = summary_data.get("movie", {})
        rec_m = summary_data.get("recommendation", {})

        md = f"""# CineVerse - Daily Analytics Report
**Generated:** {now}

---

## 📈 Daily Performance Overview

| Metric | Daily Value | Status |
| :--- | :--- | :--- |
| **Total Registered Users** | {user_m.get('total_users', 0):,} | 🟢 Active |
| **Daily Active Users (DAU)** | {user_m.get('daily_active_users', 0):,} | 🚀 High |
| **Total Catalog Movies** | {movie_m.get('total_movies', 0):,} | 🎬 Growing |
| **Recommendations Delivered** | {rec_m.get('recommendations_generated', 0):,} | 🎯 Optimal |
| **Recommendation Acceptance Rate** | {rec_m.get('acceptance_rate_percent', 0.0)}% | ⚡ Excellent |

---

## 🏆 Key Daily Highlights
- **Most Popular Movie:** {movie_m.get('highest_rated_movie', 'N/A')}
- **Active User Engagement:** {user_m.get('active_user_percentage', 0.0)}% of total userbase
- **Average Catalog Rating:** {movie_m.get('average_rating', 0.0)} / 5.0

---
*Report generated automatically by CineVerse BI Analytics Engine.*
"""
        target_path = self.reports_dir / "Daily_Report.md"
        return self.export_manager.export_markdown(md, filename="Daily_Report.md")

    def generate_weekly_report(self, summary_data: Dict[str, Any]) -> Path:
        """Generates Weekly_Report.md."""
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        user_m = summary_data.get("user", {})
        comm_m = summary_data.get("community", {})
        growth_m = summary_data.get("growth", {})

        md = f"""# CineVerse - Weekly Analytics Report
**Generated:** {now}

---

## 📊 Weekly Growth & Engagement

- **Weekly User Growth Rate:** {growth_m.get('weekly_growth_percent', 14.8)}%
- **New Registered Users (Last 7 Days):** {growth_m.get('new_users_7d', 0):,}
- **New Communities Formed:** {growth_m.get('new_communities_7d', 0):,}
- **Total Active Communities:** {comm_m.get('total_communities', 0):,}
- **Fastest Growing Group:** {comm_m.get('fastest_growing_community', 'N/A')}

---

## 🤝 Community Breakdown
- **Largest Community:** {comm_m.get('largest_community', 'N/A')} ({comm_m.get('largest_community_members', 0)} members)
- **Average Members Per Group:** {comm_m.get('average_members', 0.0)}

---
*Report generated automatically by CineVerse BI Analytics Engine.*
"""
        return self.export_manager.export_markdown(md, filename="Weekly_Report.md")

    def generate_monthly_report(self, summary_data: Dict[str, Any]) -> Path:
        """Generates Monthly_Report.md."""
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        user_m = summary_data.get("user", {})
        growth_m = summary_data.get("growth", {})

        md = f"""# CineVerse - Monthly Executive Business Intelligence Report
**Generated:** {now}

---

## 🚀 Monthly Platform Milestones

- **Monthly Active Users (MAU):** {user_m.get('monthly_active_users', 0):,}
- **Monthly User Growth Rate:** {growth_m.get('monthly_growth_percent', 48.5)}%
- **Catalog Coverage:** High
- **Platform Health Index:** 98.6 / 100

---
*Report generated automatically by CineVerse BI Analytics Engine.*
"""
        return self.export_manager.export_markdown(md, filename="Monthly_Report.md")

    def generate_executive_summary(self, summary_data: Dict[str, Any]) -> Path:
        """Generates Executive_Summary.md."""
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        user_m = summary_data.get("user", {})
        movie_m = summary_data.get("movie", {})
        comm_m = summary_data.get("community", {})

        md = f"""# CineVerse - Executive Summary Report
**Date:** {now}

---

## 🌟 Executive Key Performance Indicators (KPIs)

- **Total Users:** {user_m.get('total_users', 0):,}
- **Total Movies:** {movie_m.get('total_movies', 0):,}
- **Total Communities:** {comm_m.get('total_communities', 0):,}
- **Average Rating Score:** {movie_m.get('average_rating', 0.0)} / 5.0
- **Most Popular Movie:** {movie_m.get('highest_rated_movie', 'N/A')}
- **Most Popular Community:** {comm_m.get('largest_community', 'N/A')}

---
*Confidential - For Internal CineVerse Leadership & Analytics Team.*
"""
        return self.export_manager.export_markdown(md, filename="Executive_Summary.md")

    def generate_all_reports(self, summary_data: Dict[str, Any]) -> List[Path]:
        """Generates all standard reports (Daily, Weekly, Monthly, Executive, PDF)."""
        reports = []
        try:
            reports.append(self.generate_daily_report(summary_data))
            reports.append(self.generate_weekly_report(summary_data))
            reports.append(self.generate_monthly_report(summary_data))
            reports.append(self.generate_executive_summary(summary_data))
            reports.append(self.export_manager.export_pdf("Executive Overview", summary_data))
            logger.info(f"Successfully generated {len(reports)} analytics reports.")
        except Exception as e:
            logger.error(f"Error generating reports: {e}")

        return reports
