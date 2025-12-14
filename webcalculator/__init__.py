"""
webcalculator package

Provides the Flask application factory via create_app.
"""
from typing import Optional

# Expose create_app at package level for convenience
from .app import create_app  # noqa: F401

__all__ = ["create_app"]
