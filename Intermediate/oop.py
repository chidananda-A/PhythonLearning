# Object-Oriented Programming Examples

# Basic Class
class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    def bark(self):
        print(f"{self.name} says woof!")

my_dog = Dog("Buddy", 3)
my_dog.bark()

# Inheritance
class Puppy(Dog):
    def __init__(self, name, age, color):
        super().__init__(name, age)
        self.color = color
    
    def play(self):
        print(f"{self.name} is playing!")

my_puppy = Puppy("Max", 1, "brown")
my_puppy.bark()
my_puppy.play()

# Encapsulation
class BankAccount:
    def __init__(self):
        self.__balance = 0  # Private variable
    
    def deposit(self, amount):
        self.__balance += amount
    
    def get_balance(self):
        return self.__balance

account = BankAccount()
account.deposit(100)
print(f"\nAccount Balance: {account.get_balance()}")

# Polymorphism
class Cat:
    def speak(self):
        print("Meow!")

class Duck:
    def speak(self):
        print("Quack!")

def animal_sound(animal):
    animal.speak()

cat = Cat()
duck = Duck()
print("\nPolymorphism Example:")
animal_sound(cat)
animal_sound(duck)

# Special Methods
class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y
    
    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)
    
    def __str__(self):
        return f"Vector({self.x}, {self.y})"

v1 = Vector(2, 3)
v2 = Vector(1, 4)
v3 = v1 + v2
print(f"\nVector Addition: {v3}")
