# UNIT 2 - PYTHON PROGRAMMING
# 10.Write a program to generate a sequence of numbers using generator functions and yield keyword.


def numbers():
    for i in range(1, 6):
        yield i

for n in numbers():
    print(n)
