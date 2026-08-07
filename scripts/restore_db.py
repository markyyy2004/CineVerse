#!/usr/bin/env python3
"""Automated Database Restore CLI Script for CineVerse Platform."""

import sys
import argparse
from pathlib import Path

# Add workspace root to Python path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from src.database.restore_manager import RestoreManager
from src.utilities.logger import setup_logger

logger = setup_logger("db_restore_cli")


def main():
    parser = argparse.ArgumentParser(description="CineVerse Disaster Recovery Database Restore Utility")
    parser.add_argument("--backup-file", required=True, help="Path to binary .db file or .sql dump file")

    args = parser.parse_args()
    file_path = Path(args.backup_file)

    if not file_path.exists():
        print(f"ERROR: Backup file '{file_path}' does not exist.")
        sys.exit(1)

    restore_mgr = RestoreManager()

    logger.info(f"Restoring database from '{file_path}'...")
    if file_path.suffix == ".sql":
        success = restore_mgr.restore_from_sql_dump(file_path)
    else:
        success = restore_mgr.restore_from_file_backup(file_path)

    if success:
        print(f"SUCCESS: Database restored successfully from {file_path}")
    else:
        print(f"ERROR: Database restoration failed.")
        sys.exit(1)


if __name__ == "__main__":
    main()
