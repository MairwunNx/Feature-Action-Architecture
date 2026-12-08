from .config import Config


def database(config: Config) -> dict:
    """The Django database settings. The test runner swaps the file for an in-memory SQLite."""
    return {"ENGINE": "django.db.backends.sqlite3", "NAME": config.db_path}
