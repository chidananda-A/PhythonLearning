# Decorators Examples

# Basic Decorator
def simple_decorator(func):
    def wrapper():
        print("Before function execution")
        func()
        print("After function execution")
    return wrapper

@simple_decorator
def say_hello():
    print("Hello!")

print("Basic Decorator:")
say_hello()

# Decorator with Arguments
def repeat(num_times):
    def decorator(func):
        def wrapper(*args, **kwargs):
            for _ in range(num_times):
                result = func(*args, **kwargs)
            return result
        return wrapper
    return decorator

@repeat(num_times=3)
def greet(name):
    print(f"Hello {name}")

print("\nDecorator with Arguments:")
greet("Alice")

# Class-based Decorator
class TimerDecorator:
    def __init__(self, func):
        self.func = func
    
    def __call__(self, *args, **kwargs):
        import time
        start = time.time()
        result = self.func(*args, **kwargs)
        end = time.time()
        print(f"Execution time: {end - start:.4f} seconds")
        return result

@TimerDecorator
def heavy_computation():
    sum(range(10**6))

print("\nClass-based Decorator:")
heavy_computation()

# Decorator with Wraps (preserving metadata)
from functools import wraps

def count_calls(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        wrapper.calls += 1
        print(f"Call {wrapper.calls} of {func.__name__}")
        return func(*args, **kwargs)
    wrapper.calls = 0
    return wrapper

@count_calls
def example():
    """Example docstring"""
    pass

print("\nDecorator with Wraps:")
example()
example()
print(f"Function name: {example.__name__}")
print(f"Function doc: {example.__doc__}")
