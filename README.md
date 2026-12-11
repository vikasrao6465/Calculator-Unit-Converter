# Calculator & Unit Converter

A beginner-friendly, menu-driven Python command-line program. It does arithmetic,
converts units and currencies, and keeps running until you choose **Quit**.

## Features

- **Arithmetic:** `+`, `-`, `*`, `/` (divide-by-zero is handled)
- **Distance:** kilometers to miles, miles to kilometers
- **Temperature:** Celsius to Fahrenheit, Fahrenheit to Celsius
- **Currency:** USD, EUR, GBP, INR, JPY (fixed example rates, editable in the code)
- **Input validation:** `while` loops keep asking until the input is valid, so bad input never crashes the program

## Requirements

Python 3.8 or newer. No external packages needed.

## Run it

```bash
python calculator_converter.py
```

## Run the tests

```bash
python test_calculator_converter.py
```

## Sample run

```
=== Calculator & Converter ===
1) Arithmetic
2) Unit conversion
3) Currency conversion
4) Quit
Choose 1-4: 1
First number: abc
  Invalid input. Please enter a number, e.g. 12 or 3.5
First number: 7
Operator (+, -, *, /): *
Second number: 6
7 * 6 = 42
```

## What I practiced

- Reading input and converting text to numbers with `float()`
- Writing short functions that each do one job
- Using `if/elif` and `while` loops
- Handling bad input with `try/except` (no `eval()`)

## Project structure

```
calculator-unit-converter/
├── calculator_converter.py        # the program
├── test_calculator_converter.py   # simple tests
├── README.md
└── .gitignore
```
