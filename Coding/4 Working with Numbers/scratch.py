print(7.56);
# Prints a floating-point number (decimal number).

print(3 + 7);
# Performs addition. 3 + 7 = 10 and prints the result.

print(6 - 3);
# Performs subtraction. 6 - 3 = 3 and prints the result.

print(9.3 / 3);
# Performs division. 9.3 ÷ 3 = 3.1 and prints the result.

print(5 * 2);
# Performs multiplication. 5 × 2 = 10 and prints the result.

print(5 * 2 + 6);
# Order of operations applies: multiplication first, then addition.
# 5 × 2 = 10 → 10 + 6 = 16, prints 16.

print(5 * (2 + 6));
# Parentheses change order of operations: add first, then multiply.
# 2 + 6 = 8 → 5 × 8 = 40, prints 40.

print((5 * 2) + 6 - 2);
# Python evaluates expressions following the order of operations (PEMDAS):
# 1. Parentheses first: (5 * 2) = 10
# 2. Then addition: 10 + 6 = 16
# 3. Then subtraction: 16 - 2 = 14
# So this will print 14.

print(15 % 7);
# The % operator is called the modulus operator.
# It gives the **remainder** when the first number is divided by the second.
# 15 ÷ 7 = 2 remainder 1, so 15 % 7 = 1
# This will print 1.

print((15 % 7) + 2);
# The % operator is the modulus operator, which returns the remainder of a division.
# 15 ÷ 7 = 2 remainder 1, so 15 % 7 = 1
# Then we add 2: 1 + 2 = 3
# This will print 3.

print((15 % 7) + 2 * 7);
# Again, 15 % 7 = 1
# Next, multiplication is done first (order of operations): 2 * 7 = 14
# Then addition: 1 + 14 = 15
# This will print 15.

my_number = 7
print(my_number);
# This assigns the value 7 to the variable 'my_number'.
# print(my_number) outputs the value stored in the variable, so it prints 7.

print(str(my_number) + " is my favorite number");
# str(my_number) converts the integer 7 into a string "7".
# The + operator concatenates (joins) strings together.
# So "7" + " is my favorite number" → "7 is my favorite number"
# This will print: 7 is my favorite number

my_second_number = -6;

print(abs(my_second_number));
# The abs() function returns the **absolute value** of a number.
# Absolute value means the distance from 0 on the number line, ignoring the sign.
# So abs(-6) = 6
# This will print 6.

print(pow(3, 2));
# The pow() function calculates the value of a number raised to a power.
# Syntax: pow(base, exponent)
# In this example: 3 is the base, 2 is the exponent → 3^2 = 3 * 3 = 9
# This will print 9.

print(max(5, 8, 19, 465));
# The max() function returns the **largest value** among the numbers provided.
# In this example, max(5, 8, 19, 465) = 465
# This will print 465.

print(min(5, 8, 19, 465));
# The min() function returns the **smallest value** among the numbers provided.
# In this example, min(5, 8, 19, 465) = 5
# This will print 5.

#=======================================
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



