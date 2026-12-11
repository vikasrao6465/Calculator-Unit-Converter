"""Simple tests. Run with: python test_calculator_converter.py"""
from calculator_converter import (
    calculate, km_to_miles, miles_to_km,
    celsius_to_fahrenheit, fahrenheit_to_celsius, convert_currency,
)


def close(a, b):
    return abs(a - b) < 0.01


assert calculate(2, "+", 3) == 5
assert calculate(2, "-", 3) == -1
assert calculate(4, "*", 3) == 12
assert calculate(9, "/", 3) == 3
assert calculate(1, "/", 0) is None          # divide by zero is handled
assert close(km_to_miles(10), 6.21)
assert close(miles_to_km(1), 1.61)
assert close(celsius_to_fahrenheit(100), 212)
assert close(celsius_to_fahrenheit(0), 32)
assert close(fahrenheit_to_celsius(212), 100)
assert close(convert_currency(100, "USD", "INR"), 8300)
assert close(convert_currency(100, "USD", "USD"), 100)

print("All tests passed!")
