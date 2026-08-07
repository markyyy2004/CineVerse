"""Query Builder utility for constructing parameterized SQL statements fluently."""

from typing import List, Tuple, Any, Optional, Dict
from src.database.database_utils import sanitize_identifier


class QueryBuilder:
    """Fluent chainable SQL Query Builder supporting SELECT, JOIN, WHERE, GROUP BY, HAVING, ORDER BY, LIMIT, OFFSET."""

    def __init__(self, engine_type: str = "sqlite"):
        """Initializes QueryBuilder.
        
        Args:
            engine_type: Database engine type ('sqlite' or 'postgres').
        """
        self.engine_type = engine_type.lower()
        self._columns: List[str] = []
        self._table: str = ""
        self._joins: List[str] = []
        self._where_clauses: List[str] = []
        self._params: List[Any] = []
        self._group_by: List[str] = []
        self._having_clauses: List[str] = []
        self._order_by: List[str] = []
        self._limit: Optional[int] = None
        self._offset: Optional[int] = None

    def select(self, *columns: str) -> "QueryBuilder":
        """Specifies column projection names to select."""
        if not columns or columns == ("*",):
            self._columns = ["*"]
        else:
            self._columns = [c for c in columns]
        return self

    def from_table(self, table_name: str) -> "QueryBuilder":
        """Specifies primary target table name."""
        self._table = table_name
        return self

    def join(self, table_name: str, on_condition: str, join_type: str = "INNER") -> "QueryBuilder":
        """Appends a JOIN clause to the query."""
        j_type = join_type.upper()
        self._joins.append(f"{j_type} JOIN {table_name} ON {on_condition}")
        return self

    def where(self, condition: str, *params: Any) -> "QueryBuilder":
        """Appends a WHERE predicate clause with parameters."""
        self._where_clauses.append(condition)
        self._params.extend(params)
        return self

    def group_by(self, *columns: str) -> "QueryBuilder":
        """Appends GROUP BY column expressions."""
        self._group_by.extend(columns)
        return self

    def having(self, condition: str, *params: Any) -> "QueryBuilder":
        """Appends a HAVING clause with parameters."""
        self._having_clauses.append(condition)
        self._params.extend(params)
        return self

    def order_by(self, column: str, direction: str = "ASC") -> "QueryBuilder":
        """Appends an ORDER BY clause."""
        dir_upper = direction.upper()
        if dir_upper not in ("ASC", "DESC"):
            dir_upper = "ASC"
        self._order_by.append(f"{column} {dir_upper}")
        return self

    def limit(self, limit_val: int) -> "QueryBuilder":
        """Sets LIMIT clause value."""
        self._limit = limit_val
        return self

    def offset(self, offset_val: int) -> "QueryBuilder":
        """Sets OFFSET clause value."""
        self._offset = offset_val
        return self

    def build(self) -> Tuple[str, Tuple[Any, ...]]:
        """Constructs and returns the final SQL query string and parameter tuple."""
        if not self._table:
            raise ValueError("QueryBuilder requires a target table (call .from_table()).")

        cols_str = ", ".join(self._columns) if self._columns else "*"
        sql_parts = [f"SELECT {cols_str} FROM {self._table}"]

        if self._joins:
            sql_parts.append(" ".join(self._joins))

        if self._where_clauses:
            sql_parts.append("WHERE " + " AND ".join(self._where_clauses))

        if self._group_by:
            sql_parts.append("GROUP BY " + ", ".join(self._group_by))

        if self._having_clauses:
            sql_parts.append("HAVING " + " AND ".join(self._having_clauses))

        if self._order_by:
            sql_parts.append("ORDER BY " + ", ".join(self._order_by))

        if self._limit is not None:
            sql_parts.append(f"LIMIT {self._limit}")

        if self._offset is not None:
            sql_parts.append(f"OFFSET {self._offset}")

        full_sql = " ".join(sql_parts) + ";"
        return full_sql, tuple(self._params)
