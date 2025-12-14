import pytest
from decimal import Decimal

from webcalculator.calculator import calculate
from webcalculator.exceptions import CalculationError


def test_addition_integers():
    assert calculate(Decimal('1'), Decimal('2'), '+') == Decimal('3')


def test_subtraction_decimals():
    assert calculate(Decimal('5.5'), Decimal('2.25'), '-') == Decimal('3.25')


def test_multiplication():
    assert calculate(Decimal('2'), Decimal('3'), '*') == Decimal('6')


def test_division():
    assert calculate(Decimal('7.5'), Decimal('2.5'), '/') == Decimal('3')


def test_division_by_zero_raises():
    with pytest.raises(CalculationError):
        calculate(Decimal('1'), Decimal('0'), '/')


def test_unsupported_operator_raises():
    with pytest.raises(CalculationError):
        calculate(Decimal('1'), Decimal('2'), '%')
