# Control Flow Examples

# If-Else Statement
temperature = 25
if temperature > 30:
    print("It's hot outside")
elif 20 <= temperature <= 30:
    print("The weather is pleasant")
else:
    print("It's cold outside")

# For Loop - List Iteration
numbers = [1, 2, 3, 4, 5]
print("\nFor Loop - List Iteration:")
for num in numbers:
    print(num * 2)

# For Loop - Range
print("\nFor Loop - Range:")
for i in range(3):
    print(f"Count: {i}")

# While Loop
count = 0
print("\nWhile Loop:")
while count < 5:
    print(f"Count: {count}")
    count += 1

# Nested Control Flow
print("\nNested Control Flow:")
for i in range(1, 4):
    if i % 2 == 0:
        print(f"{i} is even")
    else:
        print(f"{i} is odd")

# Loop Control Statements
print("\nLoop Control Statements:")
for num in range(10):
    if num == 3:
        continue  # Skip iteration
    if num == 7:
        break     # Exit loop
    print(num)
