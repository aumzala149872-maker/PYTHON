# UNIT 2 - PYTHON PROGRAMMING
# 9. Write a program to demonstrate iterators and iterables in Python.

numbers = [10, 20, 30]

print("Iterable:", numbers)

it = iter(numbers)

print("Iterator values:")
print(next(it))
print(next(it))
print(next(it))
