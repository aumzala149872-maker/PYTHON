# UNIT 2 - PYTHON PROGRAMMING
# 8. Write a program to illustrate variable scope using local global and nonlocal variables.

x = 10

def outer():
    y = 20

    def inner():
        nonlocal y
        global x

        y = 30
        x = 50

        print("Nonlocal variable:", y)
        print("Global variable:", x)

    inner()

outer()

print("Global x:", x)
