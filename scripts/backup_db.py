#!/usr/bin/env python3
"""Automated Database Backup CLI Script for CineVerse Platform."""

import sys
import argparse
from pathlib import Path

# Add workspace root to Python path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from src.database.backup_manager import BackupManager
from src.utilities.logger import setup_logger

logger = setup_logger("db_backup_cli")


def main():
    parser = argparse.ArgumentParser(description="CineVerse Database Backup Utility")
    parser.add_argument("--type", choices=["file", "sql"], default="sql", help="Backup type: binary file or SQL dump")
    parser.add_argument("--output-dir", default="backups", help="Target directory for backups")
    parser.add_argument("--name", default=None, help="Custom filename for backup")

    args = parser.parse_args()
    backup_mgr = BackupManager(backup_dir=Path(args.output_dir))

    logger.info(f"Starting database backup (Type: {args.type})...")
    if args.type == "file":
        path = backup_mgr.create_file_backup(args.name)
    else:
        path = backup_mgr.create_sql_dump(args.name)

    print(f"SUCCESS: Database backup created at {path}")


if __name__ == "__main__":
    main()
