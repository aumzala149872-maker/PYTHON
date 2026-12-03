# Q2. CONSTRUCTOR AND DESTRUCTOR

class Student:
    def __init__(self, name):
        self.name = name
        print("Constructor called")

    def display(self):
        print("Name:", self.name)

    def __del__(self):
        print("Destructor called")

s1 = Student("Aum")
s1.display()

del s1
