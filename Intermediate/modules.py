# Modules Example

# Importing standard library modules
import math
from datetime import datetime

print(f"Square root of 16: {math.sqrt(16)}")
current_time = datetime.now()
print(f"Current Time: {current_time.strftime('%H:%M:%S')}")

# Importing custom modules (assuming simple_module.py exists)
# import simple_module
# simple_module.greet()

# Package Structure Example
"""
my_package/
    __init__.py
    module1.py
    module2.py
"""

# Relative imports (within a package)
"""
from . import module1
from .module2 import some_function
"""

# Module Aliases
import math as m
print(f"\nPi value: {m.pi}")

# Importing specific items
from math import factorial
print(f"Factorial of 5: {factorial(5)}")

# Checking available names in a module
print("\nMath module attributes:")
print(dir(math))
