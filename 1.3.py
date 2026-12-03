# UNIT 1 - PYTHON PROGRAMMING
# 3. Write a program to perform arithmetic relational and logical operations using Python operators.

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)
print("Floor Division:", a // b)
print("Modulus:", a % b)

print("a > b:", a > b)
print("a < b:", a < b)
print("a == b:", a == b)
print("a != b:", a != b)

print("Both are positive:", a > 0 and b > 0)
print("At least one is positive:", a > 0 or b > 0)
print("a is not zero:", not a == 0)
