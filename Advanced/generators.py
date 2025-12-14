# Generators Examples

# Simple Generator Function
def count_up_to(max):
    count = 1
    while count <= max:
        yield count
        count += 1

print("Simple Generator:")
counter = count_up_to(5)
print(next(counter))  # 1
print(next(counter))  # 2

# Iterating with for loop
print("\nGenerator in for loop:")
for num in count_up_to(3):
    print(num)

# Infinite Generator
def infinite_sequence():
    num = 0
    while True:
        yield num
        num += 1

print("\nInfinite Generator (first 5 numbers):")
inf = infinite_sequence()
for _ in range(5):
    print(next(inf))

# Generator Expression
print("\nGenerator Expression:")
squares = (x**2 for x in range(5))
for square in squares:
    print(square)

# Sending Values to Generator
def accumulator():
    total = 0
    while True:
        value = yield total
        if value is None:
            return total
        total += value

print("\nSending Values to Generator:")
acc = accumulator()
next(acc)  # Start the generator
print(acc.send(10))  # 10
print(acc.send(20))  # 30

# Generator for File Processing
print("\nFile Processing Generator:")
def read_large_file(file_name):
    with open(file_name, 'r') as f:
        while True:
            line = f.readline()
            if not line:
                break
            yield line

# Example usage (assuming 'data.txt' exists):
# for line in read_large_file('data.txt'):
#     process(line)

# Generator Pipeline
print("\nGenerator Pipeline:")
numbers = (x for x in range(10))
even_numbers = (x for x in numbers if x % 2 == 0)
squared_evens = (x**2 for x in even_numbers)
print(list(squared_evens))
