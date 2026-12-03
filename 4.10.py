# Q10. FILE POINTER USING seek() AND tell()

file = open("student.txt", "w")
file.write("Python Programming")
file.close()

file = open("student.txt", "r")

print("Current position:", file.tell())

print("Data:", file.read(6))

print("Current position:", file.tell())

file.seek(0)

print("Position after seek:", file.tell())

print("Complete data:", file.read())

file.close()
