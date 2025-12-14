# Function Examples

# Simple Function
def greet():
    print("Hello, welcome to Python!")

greet()

# Function with Parameters
def add_numbers(a, b):
    return a + b

result = add_numbers(5, 3)
print(f"\nAddition Result: {result}")

# Default Parameters
def power(base, exponent=2):
    return base ** exponent

print(f"\nPower (default exponent): {power(3)}")
print(f"Power (custom exponent): {power(3, 4)}")

# Variable Scope
global_var = 10

def scope_demo():
    local_var = 5
    print(f"\nInside function - global_var: {global_var}, local_var: {local_var}")

scope_demo()
print(f"Outside function - global_var: {global_var}")

# Lambda Functions
multiply = lambda x, y: x * y
print(f"\nLambda Multiplication: {multiply(4, 5)}")

numbers = [1, 2, 3, 4, 5]
squared = list(map(lambda x: x**2, numbers))
print(f"Squared Numbers: {squared}")

# Docstrings
def calculate_area(radius):
    """
    Calculate the area of a circle.
    
    Args:
        radius (float): Radius of the circle
    
    Returns:
        float: Area of the circle
    """
    return 3.14159 * radius ** 2

print(f"\nCircle Area: {calculate_area(2.5)}")
print("Function Documentation:")
print(calculate_area.__doc__)
