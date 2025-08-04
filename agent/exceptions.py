"""Custom exceptions for the Agentic AI."""

class AuthenticationError(Exception):
    """Raised when API key is missing or invalid."""
    pass

class ApiRequestError(Exception):
    """Raised when a request to the external API fails."""
    pass
