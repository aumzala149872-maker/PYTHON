# Q3. INSTANCE VARIABLES AND CLASS VARIABLES

class Student:
    University = "Marwadi University"

    def __init__(self, name, age):
        self.name = name
        self.age = age

s1 = Student("Aum", 20)
s2 = Student("Rahul", 21)

print("Student 1:", s1.name, s1.age)
print("Student 2:", s2.name, s2.age)

print("University :", Student.University)
