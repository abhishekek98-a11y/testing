#!/usr/bin/env python3
"""Simple calculator with basic operations and an interactive CLI.

Usage:
  - Run interactively: `python3 calculator.py`
  - Run self-tests: `python3 calculator.py --test`
"""
from __future__ import annotations
import argparse
import sys
from typing import Union

Number = Union[int, float]

def add(a: Number, b: Number) -> Number:
    return a + b

def subtract(a: Number, b: Number) -> Number:
    return a - b

def multiply(a: Number, b: Number) -> Number:
    return a * b

def divide(a: Number, b: Number) -> Number:
    if b == 0:
        raise ValueError("Division by zero")
    return a / b

def power(a: Number, b: Number) -> Number:
    return a ** b

def mod(a: int, b: int) -> int:
    if b == 0:
        raise ValueError("Modulo by zero")
    return a % b

def parse_number(s: str) -> Number:
    s = s.strip()
    if s.lower() in ("inf", "-inf"):
        raise ValueError("Invalid numeric value")
    try:
        if "." in s:
            return float(s)
        return int(s)
    except ValueError:
        return float(s)

def run_tests() -> None:
    print("Running self-tests...")
    assert add(2, 3) == 5
    assert subtract(5, 3) == 2
    assert multiply(4, 2.5) == 10.0
    assert abs(divide(5, 2) - 2.5) < 1e-9
    try:
        divide(1, 0)
        raise AssertionError("divide by zero did not raise")
    except ValueError:
        pass
    assert power(2, 3) == 8
    assert mod(10, 3) == 1
    try:
        mod(1, 0)
        raise AssertionError("mod by zero did not raise")
    except ValueError:
        pass
    print("All tests passed.")

def interactive() -> None:
    menu = (
        "\nSimple Calculator - choose an option:\n"
        "1) Add\n2) Subtract\n3) Multiply\n4) Divide\n5) Power\n6) Modulo\nq) Quit\n"
    )
    while True:
        print(menu)
        choice = input("Choose operation: ").strip().lower()
        if choice == "q":
            print("Goodbye!")
            return
        ops = {
            "1": (add, "Add"),
            "2": (subtract, "Subtract"),
            "3": (multiply, "Multiply"),
            "4": (divide, "Divide"),
            "5": (power, "Power"),
            "6": (mod, "Modulo"),
        }
        if choice not in ops:
            print("Invalid choice, try again.")
            continue
        func, label = ops[choice]
        try:
            a_str = input(f"Enter first number for {label}: ")
            b_str = input(f"Enter second number for {label}: ")
            a = parse_number(a_str)
            b = parse_number(b_str)
            result = func(a, b)
            print(f"Result: {result}")
        except Exception as e:
            print(f"Error: {e}")

def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Simple calculator CLI")
    parser.add_argument("--test", action="store_true", help="Run self-tests and exit")
    args = parser.parse_args(argv)
    if args.test:
        run_tests()
        return 0
    try:
        interactive()
    except (KeyboardInterrupt, EOFError):
        print("\nGoodbye!")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
