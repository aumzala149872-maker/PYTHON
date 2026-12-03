# UNIT 2 - PYTHON PROGRAMMING
# 7. Write a program to demonstrate list dictionary and set comprehensions.

numbers = [1, 2, 3, 4, 5]

squares = [x * x for x in numbers]
print("List comprehension:", squares)

marks = [40, 50, 60, 70]

result = {x: x + 5 for x in marks}
print("Dictionary comprehension:", result)

even = {x for x in numbers if x % 2 == 0}
print("Set comprehension:", even)
