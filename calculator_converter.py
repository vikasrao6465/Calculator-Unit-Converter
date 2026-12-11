"""
Interactive Calculator & Unit Converter
A menu-driven CLI program. It keeps running until the user chooses Quit.

Features:
  - Arithmetic: + - * /
  - Units: km <-> miles, Celsius <-> Fahrenheit
  - Currency: USD, EUR, GBP, INR, JPY (fixed example rates)
"""

KM_PER_MILE = 1.609344

# How many units of each currency equal 1 USD (example values, edit freely)
EXCHANGE_RATES = {"USD": 1.0, "EUR": 0.92, "GBP": 0.79, "INR": 83.0, "JPY": 150.0}


# ---------- Input helpers (validation with while loops) ----------

def get_number(prompt):
    """Ask until the user types a valid number."""
    while True:
        text = input(prompt).strip()
        try:
            return float(text)
        except ValueError:
            print("  Invalid input. Please enter a number, e.g. 12 or 3.5")


def get_choice(prompt, valid_choices):
    """Ask until the user types one of the valid choices."""
    while True:
        choice = input(prompt).strip().upper()
        if choice in valid_choices:
            return choice
        print(f"  Invalid choice. Pick one of: {', '.join(valid_choices)}")


# ---------- Pure calculation functions (no input/print) ----------

def calculate(a, op, b):
    """Return the result, or None when dividing by zero."""
    if op == "+":
        return a + b
    if op == "-":
        return a - b
    if op == "*":
        return a * b
    if b == 0:
        return None
    return a / b


def km_to_miles(km):
    return km / KM_PER_MILE


def miles_to_km(miles):
    return miles * KM_PER_MILE


def celsius_to_fahrenheit(c):
    return c * 9 / 5 + 32


def fahrenheit_to_celsius(f):
    return (f - 32) * 5 / 9


def convert_currency(amount, from_code, to_code):
    usd = amount / EXCHANGE_RATES[from_code]
    return usd * EXCHANGE_RATES[to_code]


# ---------- Menu actions ----------

def do_arithmetic():
    a = get_number("First number: ")
    op = get_choice("Operator (+, -, *, /): ", ["+", "-", "*", "/"])
    b = get_number("Second number: ")
    result = calculate(a, op, b)
    if result is None:
        print("Error: cannot divide by zero.")
    else:
        print(f"{a:g} {op} {b:g} = {result:g}")


# Each unit conversion: label, prompt, function, output format
UNIT_OPTIONS = {
    "1": ("Kilometers to miles", "Kilometers: ", km_to_miles, "{} km = {:.2f} miles"),
    "2": ("Miles to kilometers", "Miles: ", miles_to_km, "{} miles = {:.2f} km"),
    "3": ("Celsius to Fahrenheit", "Celsius: ", celsius_to_fahrenheit, "{} C = {:.2f} F"),
    "4": ("Fahrenheit to Celsius", "Fahrenheit: ", fahrenheit_to_celsius, "{} F = {:.2f} C"),
}


def do_unit_conversion():
    for key, option in UNIT_OPTIONS.items():
        print(f"  {key}) {option[0]}")
    choice = get_choice("Choose 1-4: ", list(UNIT_OPTIONS))
    _, prompt, func, template = UNIT_OPTIONS[choice]
    value = get_number(prompt)
    print(template.format(f"{value:g}", func(value)))


def do_currency():
    codes = list(EXCHANGE_RATES)
    print("Currencies:", ", ".join(codes))
    amount = get_number("Amount: ")
    while amount < 0:
        print("  Amount cannot be negative.")
        amount = get_number("Amount: ")
    from_code = get_choice("From: ", codes)
    to_code = get_choice("To: ", codes)
    result = convert_currency(amount, from_code, to_code)
    print(f"{amount:,.2f} {from_code} = {result:,.2f} {to_code}")


def show_menu():
    print("\n=== Calculator & Converter ===")
    print("1) Arithmetic")
    print("2) Unit conversion")
    print("3) Currency conversion")
    print("4) Quit")


# ---------- Main loop ----------

def main():
    while True:
        show_menu()
        choice = get_choice("Choose 1-4: ", ["1", "2", "3", "4"])
        if choice == "1":
            do_arithmetic()
        elif choice == "2":
            do_unit_conversion()
        elif choice == "3":
            do_currency()
        else:
            print("Goodbye!")
            break


if __name__ == "__main__":
    main()
