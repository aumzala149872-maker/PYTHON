# UNIT 1 - PYTHON PROGRAMMING
# 4. Write a program to demonstrate string operations including slicing formatting and built-in string functions.
name = "Python Programming"

print("String:", name)
print("First character:", name[0])
print("Last character:", name[-1])
print("Slicing:", name[0:6])
print("Reverse:", name[::-1])

print("Uppercase:", name.upper())
print("Lowercase:", name.lower())
print("Length:", len(name))
print("Replace:", name.replace("Python", "Java"))
print("Count:", name.count("m"))

print("My name is {}".format("Aum"))
print(f"My name is {name}")
