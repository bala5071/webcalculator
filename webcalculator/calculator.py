"""
Core calculation engine using Decimal for precise arithmetic.
"""
from decimal import Decimal, localcontext
from typing import Literal

from .exceptions import CalculationError


def calculate(a: Decimal, b: Decimal, operator: Literal['+', '-', '*', '/'], precision: int = 28) -> Decimal:
    """Perform arithmetic with configurable Decimal precision.

    Args:
        a: first operand as Decimal
        b: second operand as Decimal
        operator: one of '+', '-', '*', '/'
        precision: number of significant digits for the operation

    Returns:
        Decimal: result of operation

    Raises:
        CalculationError: for division by zero or unsupported operator
    """
    if operator not in ('+', '-', '*', '/'):
        raise CalculationError(f"Unsupported operator: {operator}")

    if operator == '/' and b == Decimal('0'):
        raise CalculationError("Division by zero")

    with localcontext() as ctx:
        # Set precision for the operation; using localcontext so we don't mutate global
        ctx.prec = precision
        if operator == '+':
            return a + b
        if operator == '-':
            return a - b
        if operator == '*':
            return a * b
        if operator == '/':
            return a / b

    # Should not reach here
    raise CalculationError("Calculation failed due to unknown error")
