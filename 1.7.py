# UNIT 1 - PYTHON PROGRAMMING
# 7. Write a program to create a dictionary and demonstrate dictionary methods and iteration.

student = {
    "name": "Aum",
    "age": 20,
    "course": "Python"
}

print("Dictionary:", student)
print("Name:", student["name"])

student["age"] = 21
student["city"] = "Rajkot"

print("Keys:", student.keys())
print("Values:", student.values())

for key, value in student.items():
    print(key, ":", value)
