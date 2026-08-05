"""Main entry point for CineVerse Command Line Interface (CLI)."""

import sys
from config.settings import settings
from src.utilities.logger import setup_logger

logger = setup_logger(__name__)


def configure_terminal_encoding() -> None:
    """Configures stdout encoding to handle Unicode characters across all operating systems."""
    if hasattr(sys.stdout, "reconfigure"):
        try:
            sys.stdout.reconfigure(encoding="utf-8")
        except Exception:
            pass


def display_welcome_banner() -> None:
    """Prints the application banner to standard output safely."""
    configure_terminal_encoding()
    try:
        banner = f"""
======================================================================
     🎬 {settings.APP_NAME} - {settings.TAGLINE} 🎬
                 Version: {settings.APP_VERSION}
======================================================================
"""
        print(banner)
    except UnicodeEncodeError:
        banner = f"""
======================================================================
     [+] {settings.APP_NAME} - {settings.TAGLINE} [+]
                 Version: {settings.APP_VERSION}
======================================================================
"""
        print(banner)


def main() -> None:
    """Main execution function for the CineVerse CLI."""
    logger.info(f"Starting {settings.APP_NAME} v{settings.APP_VERSION}")
    display_welcome_banner()
    print("Welcome to CineVerse! Phase 1 (Foundation & Architecture) initialized.")
    print("Phase 2 (Synthetic Dataset Generator) ready to begin.\n")


if __name__ == "__main__":
    main()
