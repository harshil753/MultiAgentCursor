"""
A simple calculator application with some intentional errors
for testing the multi-agent file management system.
"""

# Missing import - should import math
import os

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
    # Error: No check for division by zero
    return a / b

def calculate_power(base, exponent):
    """Calculate base raised to the power of exponent."""
    # Error: Using ** instead of math.pow, but math is not imported
    return base ** exponent

def calculate_square_root(number):
    """Calculate the square root of a number."""
    # Error: math.sqrt is not available because math is not imported
    return math.sqrt(number)

def calculate_circle_area(radius):
    """Calculate the area of a circle."""
    # Error: math.pi is not available
    return math.pi * radius * radius

def process_list(numbers):
    """Process a list of numbers and return statistics."""
    # Error: No check if list is empty
    total = sum(numbers)
    average = total / len(numbers)  # Will fail if list is empty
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
    # Error: Inefficient approach, should use set
    duplicates = []
    for i in range(len(items)):
        for j in range(i + 1, len(items)):
            if items[i] == items[j] and items[i] not in duplicates:
                duplicates.append(items[i])
    return duplicates

def validate_email(email):
    """Validate an email address."""
    # Error: Very basic validation, missing proper regex
    if '@' in email and '.' in email:
        return True
    return False

def read_file_content(filename):
    """Read content from a file."""
    # Error: File not closed properly, should use context manager
    file = open(filename, 'r')
    content = file.read()
    return content

def write_to_file(filename, content):
    """Write content to a file."""
    # Error: File not closed properly, should use context manager
    file = open(filename, 'w')
    file.write(content)
    # Missing file.close()

# Main execution block
if __name__ == "__main__":
    # Error: No error handling
    result = divide_numbers(10, 0)  # Will cause ZeroDivisionError
    print(f"Division result: {result}")
    
    # Error: No error handling
    sqrt_result = calculate_square_root(16)
    print(f"Square root: {sqrt_result}")
    
    # Error: No error handling
    empty_list_result = process_list([])  # Will cause ZeroDivisionError
    print(f"Empty list stats: {empty_list_result}")
