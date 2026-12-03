# UNIT 1 - PYTHON PROGRAMMING
# 9. Write a program to define and use user-defined functions with different types of arguments.

# No argument
def greet():
    print("Hello")

# Positional arguments
def add(a, b):
    print("Sum:", a + b)

# Default argument
def message(name="Student"):
    print("Hello", name)

# Keyword arguments
def student(name, age):
    print("Name:", name)
    print("Age:", age)

greet()

add(10, 20)

message()
message("Aum")

student(age=20, name="Aum")
