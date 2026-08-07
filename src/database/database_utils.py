"""Database utility functions for SQL parsing, parameter placeholder formatting, and row conversion."""

import sqlite3
from typing import Any, Dict, List, Tuple, Union


def get_placeholder(engine_type: str = "sqlite") -> str:
    """Returns parameter placeholder based on database engine ('sqlite' -> '?', 'postgres' -> '%s')."""
    if engine_type.lower() in ("postgres", "postgresql"):
        return "%s"
    return "?"


def format_placeholders(count: int, engine_type: str = "sqlite") -> str:
    """Formats a comma-separated string of parameter placeholders for SQL IN/INSERT clauses."""
    ph = get_placeholder(engine_type)
    return ", ".join([ph] * count)


def dict_factory(cursor: sqlite3.Cursor, row: Tuple[Any, ...]) -> Dict[str, Any]:
    """Converts SQLite tuple row result into dictionary using cursor description headers."""
    fields = [column[0] for column in cursor.description]
    return {key: value for key, value in zip(fields, row)}


def sanitize_identifier(identifier: str) -> str:
    """Sanitizes table or column identifier string to prevent SQL injection in DDL/DML."""
    if not identifier:
        raise ValueError("Identifier cannot be empty.")
    # Allow alphanumeric characters and underscores only
    clean = "".join(c for c in identifier if c.isalnum() or c == "_")
    if not clean:
        raise ValueError(f"Invalid identifier name: {identifier}")
    return clean
