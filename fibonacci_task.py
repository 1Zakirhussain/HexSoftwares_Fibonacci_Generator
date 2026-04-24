"""
Project: Fibonacci Generator
Author: Zakir Hussain
Date: 2026-04-24
Internship: Hex Softwares
Description: Generate Fibonacci series up to n terms
"""

def generate_fibonacci(n):
    """Generate Fibonacci series up to n terms."""
    if n <= 0:
        return []
    elif n == 1:
        return [0]
    elif n == 2:
        return [0, 1]
    
    fibonacci_series = [0, 1]
    for i in range(2, n):
        next_term = fibonacci_series[-1] + fibonacci_series[-2]
        fibonacci_series.append(next_term)
    
    return fibonacci_series

# Main program
print("=" * 40)
print("     FIBONACCI GENERATOR")
print("=" * 40)

try:
    n = int(input("Enter number of terms: "))
    
    if n <= 0:
        print("Please enter a positive number!")
    else:
        result = generate_fibonacci(n)
        print(f"\nFibonacci series ({n} terms):")
        print(result)
        
except ValueError:
    print("Invalid input! Please enter a valid number.")