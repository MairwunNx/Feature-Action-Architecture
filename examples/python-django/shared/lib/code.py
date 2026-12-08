import secrets
from typing import Callable

ALPHABET = "abcdefghijkmnpqrstuvwxyz23456789"

type NewCode = Callable[[], str]


def new_code(length: int = 6) -> str:
    """A random short code, such as "k3x9q2"."""
    return "".join(secrets.choice(ALPHABET) for _ in range(length))
