"""CLI script to create or bootstrap the CineVerse administrator account.

Usage:
    python -m scripts.create_admin
    python scripts/create_admin.py --username admin --email admin@cineverse.com --password secretpass
"""

import argparse
import getpass
import sys
import uuid
from typing import Optional

from src.database.database_manager import default_db_manager
from src.database.migrations import MigrationManager
from src.database.repository import UserRepository
from src.api.security import hash_password


def create_admin_account(
    username: str,
    email: str,
    password: str,
    full_name: str = "CineVerse Administrator",
    force: bool = False,
) -> bool:
    """Creates an administrator account in the CineVerse database."""
    # Ensure migrations are up to date
    MigrationManager(default_db_manager).run_migrations()

    user_repo = UserRepository(default_db_manager)
    db = default_db_manager

    # Check for existing ADMIN user
    existing_admin = db.fetch_one("SELECT * FROM users WHERE role = 'ADMIN';")
    if existing_admin and not force:
        print(f"[!] An ADMIN account already exists ('{existing_admin.get('username')}').")
        print("    Use --force flag if you wish to create an additional administrator or override.")
        return False

    # Check if username already exists
    existing_user = user_repo.get_by_username(username)
    if existing_user:
        if force or existing_user.get("role") == "ADMIN":
            print(f"[*] Updating existing account '{username}' to ADMIN role...")
            user_repo.update(
                existing_user["id"],
                {
                    "role": "ADMIN",
                    "password": hash_password(password),
                    "email": email,
                    "is_active": 1,
                },
            )
            print(f"[OK] Successfully updated '{username}' to ADMIN.")
            return True
        else:
            print(f"[!] Username '{username}' already exists as a normal USER. Use --force to promote.")
            return False

    # Create new ADMIN user
    admin_id = str(uuid.uuid4())[:8]
    user_dict = {
        "id": admin_id,
        "username": username,
        "full_name": full_name,
        "email": email,
        "password": hash_password(password),
        "role": "ADMIN",
        "is_active": 1,
        "activity_level": "Administrator",
        "social_score": 100,
        "join_date": "2026-08-09",
    }
    user_repo.create(user_dict)
    print(f"[OK] Administrator account '{username}' ({email}) created successfully (ID: {admin_id}).")
    return True



def main():
    parser = argparse.ArgumentParser(description="Create CineVerse Admin Account")
    parser.add_argument("--username", type=str, help="Admin username")
    parser.add_argument("--email", type=str, help="Admin email address")
    parser.add_argument("--password", type=str, help="Admin password")
    parser.add_argument("--force", action="store_true", help="Force admin creation even if an admin exists")
    args = parser.parse_args()

    username = args.username
    email = args.email
    password = args.password

    # Interactive prompts if arguments not supplied
    if not username:
        username = input("Admin username [default: admin]: ").strip() or "admin"

    if not email:
        email = input(f"Admin email [default: {username}@cineverse.com]: ").strip() or f"{username}@cineverse.com"

    if not password:
        while True:
            password = getpass.getpass("Admin password: ").strip()
            if not password:
                print("Password cannot be empty. Please try again.")
                continue
            confirm = getpass.getpass("Confirm password: ").strip()
            if password != confirm:
                print("Passwords do not match. Please try again.")
                continue
            break

    success = create_admin_account(
        username=username,
        email=email,
        password=password,
        force=args.force,
    )
    if not success:
        sys.exit(1)


if __name__ == "__main__":
    main()
