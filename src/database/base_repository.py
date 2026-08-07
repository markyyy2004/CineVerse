"""Base Repository abstract class implementing generic CRUD operations for database entities."""

from typing import Any, Dict, List, Optional, Tuple, Generic, TypeVar
from src.database.database_manager import DatabaseManager, default_db_manager
from src.database.database_cache import DatabaseCache, default_db_cache
from src.database.database_utils import format_placeholders, sanitize_identifier, get_placeholder

T = TypeVar("T")


class BaseRepository(Generic[T]):
    """Generic repository base implementing CRUD operations (create, get_by_id, get_all, update, delete, exists, count)."""

    def __init__(
        self,
        table_name: str,
        id_column: str = "id",
        db_manager: Optional[DatabaseManager] = None,
        cache: Optional[DatabaseCache] = None,
    ):
        """Initializes BaseRepository instance.
        
        Args:
            table_name: Target database table name.
            id_column: Primary key column name.
            db_manager: DatabaseManager instance.
            cache: DatabaseCache instance.
        """
        self.table_name = sanitize_identifier(table_name)
        self.id_column = sanitize_identifier(id_column)
        self.db = db_manager or default_db_manager
        self.cache = cache or default_db_cache
        self.ph = get_placeholder(self.db.connection_manager.db_type)

    def create(self, data: Dict[str, Any]) -> Any:
        """Inserts a new record into the entity table."""
        keys = list(data.keys())
        values = list(data.values())
        
        cols_str = ", ".join([sanitize_identifier(k) for k in keys])
        placeholders_str = format_placeholders(len(values), self.db.connection_manager.db_type)
        
        sql = f"INSERT INTO {self.table_name} ({cols_str}) VALUES ({placeholders_str});"
        res = self.db.execute_query(sql, tuple(values))
        self.cache.invalidate_all()
        return res

    def get_by_id(self, entity_id: Any) -> Optional[Dict[str, Any]]:
        """Retrieves a single entity by primary key ID."""
        sql = f"SELECT * FROM {self.table_name} WHERE {self.id_column} = {self.ph};"
        params = (str(entity_id),)
        
        cached = self.cache.get(sql, params)
        if cached is not None:
            return cached

        res = self.db.fetch_one(sql, params)
        if res is not None:
            self.cache.set(sql, params, res)
        return res

    def get_all(self, limit: int = 100, offset: int = 0) -> List[Dict[str, Any]]:
        """Retrieves all entity records with pagination."""
        sql = f"SELECT * FROM {self.table_name} LIMIT {int(limit)} OFFSET {int(offset)};"
        cached = self.cache.get(sql, ())
        if cached is not None:
            return cached

        res = self.db.fetch_all(sql, ())
        self.cache.set(sql, (), res)
        return res

    def update(self, entity_id: Any, data: Dict[str, Any]) -> bool:
        """Updates fields of an existing record matching primary key ID."""
        if not data:
            return False

        set_clauses = [f"{sanitize_identifier(k)} = {self.ph}" for k in data.keys()]
        values = list(data.values()) + [str(entity_id)]
        
        sql = f"UPDATE {self.table_name} SET {', '.join(set_clauses)} WHERE {self.id_column} = {self.ph};"
        rows = self.db.execute_query(sql, tuple(values))
        self.cache.invalidate_all()
        return rows > 0

    def delete(self, entity_id: Any) -> bool:
        """Deletes a record by primary key ID."""
        sql = f"DELETE FROM {self.table_name} WHERE {self.id_column} = {self.ph};"
        rows = self.db.execute_query(sql, (str(entity_id),))
        self.cache.invalidate_all()
        return rows > 0

    def exists(self, entity_id: Any) -> bool:
        """Checks if a record exists for given primary key ID."""
        sql = f"SELECT 1 FROM {self.table_name} WHERE {self.id_column} = {self.ph} LIMIT 1;"
        res = self.db.fetch_one(sql, (str(entity_id),))
        return res is not None

    def count(self, where_clause: str = "", params: Tuple[Any, ...] = ()) -> int:
        """Returns row count matching optional criteria."""
        where_str = f"WHERE {where_clause}" if where_clause else ""
        sql = f"SELECT COUNT(*) AS total FROM {self.table_name} {where_str};"
        res = self.db.fetch_one(sql, params)
        if res and "total" in res:
            return int(res["total"])
        return 0

    def find_by(self, criteria: Dict[str, Any], limit: int = 100) -> List[Dict[str, Any]]:
        """Finds records matching criteria key-value equality conditions."""
        if not criteria:
            return self.get_all(limit=limit)

        where_parts = [f"{sanitize_identifier(k)} = {self.ph}" for k in criteria.keys()]
        values = tuple(criteria.values())
        
        sql = f"SELECT * FROM {self.table_name} WHERE {' AND '.join(where_parts)} LIMIT {int(limit)};"
        return self.db.fetch_all(sql, values)
