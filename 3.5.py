# Q5. CURRENT DATE AND TIME USING DATETIME MODULE

from datetime import datetime

now = datetime.now()

print("Current date:", now.date())
print("Current time:", now.time())
print("Current date and time:", now)
