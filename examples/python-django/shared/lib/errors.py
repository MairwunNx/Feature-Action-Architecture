class InvalidInput(Exception):
    """The input breaks a business rule. The app answers 400."""


class NotFound(Exception):
    """The thing the client asked for doesn't exist. The app answers 404."""
