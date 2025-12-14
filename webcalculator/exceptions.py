"""
Custom exceptions for webcalculator application.
"""

class ValidationError(Exception):
    """Raised when input parsing or validation fails.

    This exception is intended to be shown to users (safe message).
    """


class CalculationError(Exception):
    """Raised for errors during calculation (e.g., division by zero).

    Use this to represent operational problems that the client should be
    informed about in a user-friendly way.
    """
