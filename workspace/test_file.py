"""
A simple calculator application with some intentional errors
for testing the multi-agent file management system.
"""

# Import the required modules
import os
import math
import re


def add_numbers(a, b):
    """Add two numbers together."""
    return a + b  # This is correct

def subtract_numbers(a, b):
    """Subtract b from a."""
    return a - b  # This is correct

def multiply_numbers(a, b):
    """Multiply two numbers."""
    result = a * b
    return result  # This is correct

def divide_numbers(a, b):
    """Divide a by b."""
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b

def calculate_power(base, exponent):
    """Calculate base raised to the power of exponent."""
    return math.pow(base, exponent)

def calculate_square_root(number):
    """Calculate the square root of a number."""
    return math.sqrt(number)

def calculate_circle_area(radius):
    """Calculate the area of a circle."""
    return math.pi * radius * radius

def process_list(numbers):
    """Process a list of numbers and return statistics."""
    if not numbers:
        raise ValueError("List is empty")
    total = sum(numbers)
    average = total / len(numbers)  # This will be safe now
    maximum = max(numbers)
    minimum = min(numbers)
    return {
        'total': total,
        'average': average,
        'max': maximum,
        'min': minimum
    }

def find_duplicates(items):
    """Find duplicate items in a list."""
    return list(set([item for item in items if items.count(item) > 1]))


def validate_email(email):
    """Validate an email address using regex."""
    regex = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(regex, email) is not None

def read_file_content(filename):
    """Read content from a file."""
    with open(filename, 'r') as file:
        content = file.read()
    return content

def write_to_file(filename, content):
    """Write content to a file."""
    with open(filename, 'w') as file:
        file.write(content)

# Main execution block
if __name__ == "__main__":
    try:
        result = divide_numbers(10, 0)
        print(f"Division result: {result}")
    except ValueError as e:
        print(f"Error: {e}")

    try:
        sqrt_result = calculate_square_root(16)
        print(f"Square root: {sqrt_result}")
    except Exception as e:
        print(f"Error: {e}")

    try:
        empty_list_result = process_list([])
        print(f"Empty list stats: {empty_list_result}")
    except ValueError as e:
        print(f"Error: {e}")