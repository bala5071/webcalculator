"""
Utility helpers for parsing and validating inputs into CalculationRequest.
"""
from dataclasses import dataclass
from decimal import Decimal, InvalidOperation
from typing import Literal

from .exceptions import ValidationError

@dataclass
class CalculationRequest:
    a: Decimal
    b: Decimal
    operator: Literal['+', '-', '*', '/']


def parse_decimal(value: str) -> Decimal:
    """Parse a string into Decimal with validation.

    Args:
        value: The input string representing a number.

    Returns:
        Decimal: Parsed Decimal instance.

    Raises:
        ValidationError: If value is None, empty, or cannot be parsed.
    """
    if value is None:
        raise ValidationError("Input is required")
    s = str(value).strip()
    if s == "":
        raise ValidationError("Input is required")
    try:
        # Do not allow grouping commas by default.
        return Decimal(s)
    except (InvalidOperation, ValueError) as exc:
        raise ValidationError(f"Value '{value}' is not a valid decimal") from exc


def validate_operator(op: str) -> str:
    """Normalize operator input to one of '+', '-', '*', '/'.

    Accepts symbolic or textual synonyms.
    """
    if op is None:
        raise ValidationError("Operator is required")
    o = str(op).strip().lower()
    mapping = {
        "+": "+", "add": "+", "addition": "+", "plus": "+",
        "-": "-", "sub": "-", "subtract": "-", "minus": "-",
        "*": "*", "x": "*", "mul": "*", "multiply": "*", "times": "*",
        "/": "/", "div": "/", "divide": "/",
    }
    if o in mapping:
        return mapping[o]
    raise ValidationError(f"Operator '{op}' is not supported. Use one of +, -, *, /")


def build_request(a_str: str, b_str: str, operator_str: str) -> CalculationRequest:
    """Build a CalculationRequest from string inputs.

    Performs parsing and operator normalization.
    """
    a = parse_decimal(a_str)
    b = parse_decimal(b_str)
    op = validate_operator(operator_str)
    return CalculationRequest(a=a, b=b, operator=op)
