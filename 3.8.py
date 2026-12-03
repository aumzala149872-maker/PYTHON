# Q8. BASIC REGULAR EXPRESSION PATTERN MATCHING

import re

text = "My phone number is 9999999999"

pattern = r"\d+"

result = re.search(pattern, text)

if result:
    print("Number found:", result.group())
else:
    print("Number not found")
