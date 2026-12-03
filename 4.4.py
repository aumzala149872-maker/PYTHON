# Q4. INSTANCE, CLASS AND STATIC METHODS

class Student:
    college = "ABC College"

    def display(self):
        print("Instance method")

    @classmethod
    def show_college(cls):
        print("College:", cls.college)

    @staticmethod
    def add(a, b):
        print("Sum:", a + b)

s = Student()

s.display()
Student.show_college()
Student.add(10, 20)
