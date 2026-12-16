"""Errors raised on purpose by this package.

They say what went wrong, not how to report it: the HTTP status codes are chosen in `api/app.py`.
Messages are in Spanish because they reach the user (web UI, CLI).
"""

from __future__ import annotations


class RagError(Exception):
    """Base class for the errors this package raises on purpose."""


class ConfigError(RagError):
    """The configuration is invalid or incomplete (environment variables, model, API key)."""


class MissingCredentials(ConfigError):
    """No API key is configured for the selected provider."""


class DatabaseError(RagError):
    """The database can't be reached or isn't indexed."""


class GenerationError(RagError):
    """Calling the language model failed."""


class ModelUnavailable(GenerationError):
    """The model's server or API is overloaded or unavailable."""


class RateLimited(GenerationError):
    """The model's server or API rejected the request for too many requests."""


class ModelTimeout(GenerationError):
    """The model didn't answer in time."""
