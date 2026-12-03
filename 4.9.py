# Q9. READ AND WRITE DATA USING DIFFERENT FILE MODES

# Write mode
file = open("student.txt", "w")
file.write("Aum\nPython Programming")
file.close()

# Read mode
file = open("student.txt", "r")
print("Data:")
print(file.read())
file.close()

# Append mode
file = open("student.txt", "a")
file.write("\nMarwadi University")
file.close()

# Read again
file = open("student.txt", "r")
print("\n")
print("Updated data:")
print("\n")
print(file.read())
file.close()
