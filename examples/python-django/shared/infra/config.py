import os
from dataclasses import dataclass


@dataclass(frozen=True)
class Config:
    port: int
    base_url: str
    db_path: str


def load_config() -> Config:
    return Config(
        port=int(os.environ.get("PORT", 3000)),
        base_url=os.environ.get("BASE_URL", "http://localhost:3000"),
        db_path=os.environ.get("DB_PATH", "links.sqlite3"),
    )
