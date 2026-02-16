from math import *

print(round(6.5));
# round() rounds a number to the nearest integer.
# If the decimal part is 0.5 or higher, it rounds **up**.
# 6.5 → 6 (Python uses “round half to even” rule in Python 3)
# This will print 6.

print(floor(4.6));
# floor() returns the **largest integer less than or equal** to the number.
# 4.6 → 4
# This will print 4.

print(ceil(4.6));
# ceil() returns the **smallest integer greater than or equal** to the number.
# 4.6 → 5
# This will print 5.

print(sqrt(90));
# sqrt() calculates the **square root** of a number.
# √90 ≈ 9.4868
# This will print approximately 9.486832980505138