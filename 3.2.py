# Q2. DIFFERENT IMPORT MECHANISMS IN PYTHON

import math

print("Square root:", math.sqrt(25))

from math import pi

print("Value of pi:", pi)

from math import sqrt as s

print("Square root:", s(36))

import math as m

print("Power:", m.pow(2, 3))
