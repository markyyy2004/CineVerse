"""Service for recording Admin activity logs and managing admin backend operations."""

import json
import uuid
from typing import Any, Dict, List, Optional
from src.database.database_manager import DatabaseManager, default_db_manager


class AdminService:
    """Manages admin audit logging and system moderation tasks."""

    def __init__(self, db_manager: Optional[DatabaseManager] = None):
        self.db = db_manager or default_db_manager

    def log_activity(
        self,
        admin_id: str,
        action: str,
        target_entity: str,
        target_id: Optional[str] = None,
        details: Optional[Dict[str, Any]] = None,
    ) -> str:
        """Records an admin action in the admin_activity_log database table."""
        log_id = str(uuid.uuid4())[:8]
        details_str = json.dumps(details) if details else ""
        sql = """
            INSERT INTO admin_activity_log (id, admin_id, action, target_entity, target_id, details)
            VALUES (?, ?, ?, ?, ?, ?);
        """
        try:
            self.db.execute_query(sql, (log_id, admin_id, action, target_entity, target_id, details_str))
        except Exception as e:
            print(f"Warning: Could not record admin activity log: {e}")
        return log_id

    def get_activity_logs(self, limit: int = 50, offset: int = 0) -> List[Dict[str, Any]]:
        """Retrieves recent admin activity audit logs."""
        sql = f"""
            SELECT l.*, u.username as admin_username
            FROM admin_activity_log l
            LEFT JOIN users u ON l.admin_id = u.id
            ORDER BY l.created_at DESC
            LIMIT {int(limit)} OFFSET {int(offset)};
        """
        return self.db.fetch_all(sql)

    def get_system_analytics(self) -> Dict[str, Any]:
        """Calculates accurate database counts and system analytics."""
        users_count = self.db.fetch_one("SELECT COUNT(*) as c FROM users;")
        active_users_count = self.db.fetch_one("SELECT COUNT(*) as c FROM users WHERE is_active = 1 OR is_active IS NULL;")
        movies_count = self.db.fetch_one("SELECT COUNT(*) as c FROM movies WHERE is_active = 1 OR is_active IS NULL;")
        ratings_count = self.db.fetch_one("SELECT COUNT(*) as c FROM ratings;")
        reviews_count = self.db.fetch_one("SELECT COUNT(*) as c FROM reviews;")
        communities_count = self.db.fetch_one("SELECT COUNT(*) as c FROM communities;")
        watchlists_count = self.db.fetch_one("SELECT COUNT(*) as c FROM watchlists;")

        avg_rating_row = self.db.fetch_one("SELECT AVG(score) as avg_score FROM ratings;")
        avg_rating = round(float(avg_rating_row["avg_score"]), 2) if avg_rating_row and avg_rating_row.get("avg_score") else 0.0

        return {
            "total_users": users_count["c"] if users_count else 0,
            "active_users": active_users_count["c"] if active_users_count else 0,
            "total_movies": movies_count["c"] if movies_count else 0,
            "total_ratings": ratings_count["c"] if ratings_count else 0,
            "total_reviews": reviews_count["c"] if reviews_count else 0,
            "total_communities": communities_count["c"] if communities_count else 0,
            "total_watchlists": watchlists_count["c"] if watchlists_count else 0,
            "average_rating": avg_rating,
        }
