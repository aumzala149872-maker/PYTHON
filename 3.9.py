# Q9. RE MODULE FUNCTIONS - MATCH, SEARCH AND FINDALL

import re

text = "Python is easy. Python is powerful."

result = re.match("Python", text)

if result:
    print("Match:", result.group())
else:
    print("Match not found")

result = re.search("easy", text)

if result:
    print("Search:", result.group())
else:
    print("Search not found")

result = re.findall("Python", text)

print("Find all:", result)
