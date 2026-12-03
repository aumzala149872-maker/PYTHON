# Q10. EXTRACT INFORMATION FROM TEXT FILE USING REGEX

import re

with open("data.txt", "r") as file:
    text = file.read()

emails = re.findall(r'[\w.-]+@[\w.-]+', text)
phones = re.findall(r'\d{10}', text)

print("Email:", emails)
print("Phone:", phones)
