print("yellow\nwhite\nblack");
# \n is called an escape character.
# It means "new line", so each word prints on a separate line.

print("yellow \"white\"");

phrase = "yellow white"
# \" allows you to print double quotation marks inside a string.
# Without the backslash (\), Python would think the string ends early.

print(phrase);

# This prints the value stored inside the variable "phrase".

print(phrase + " is my favorite color");

# The + symbol is used to concatenate (combine) strings.
# It joins the value of "phrase" with another string.

# To use a function (method) on a string, you use a dot (.)
# after the variable name, followed by parentheses ().
# The parentheses are required to execute the function.
print(phrase.upper());

# .capitalize() is a string method.
# It makes the first letter uppercase and the rest lowercase.

print(phrase.isupper());
# .isupper() is a string method that checks if all letters in the string are uppercase.
# It returns a Boolean value: True if all letters are uppercase, False if any letter is lowercase.


print(phrase.upper().isupper());
# .upper() converts all letters in the string to uppercase.
# Then .isupper() checks if all letters are uppercase.
# Since we just converted it to uppercase, it will return True.

print(len(phrase));
# len() is a built-in function that counts the number of characters in a string,
# including letters, spaces, and punctuation.
# Example: "Hello" → len("Hello") = 5

print(phrase[4]);
# Square brackets [ ] allow you to access a specific character in the string.
# Strings are indexed starting at 0, so phrase[4] means the 5th character.
# Example: phrase = "Hello" → phrase[4] = "o"

print(phrase.index("y"));
# The .index() method searches the string for the first occurrence of the specified character or substring.
# It returns the **position (index)** of that character, starting from 0.
# Example: if phrase = "yellow", phrase.index("y") → 0, because "y" is the first character.

print(phrase.index("yellow"));
# It will show 0 because the substring "yellow" starts at the very beginning of the string.
# Python counts positions starting from 0, so the first character of the string is at index 0.

print(phrase.index("white"));
# It will show 7 because the substring "white" starts after the word "Yellow ".

print(phrase.replace("yellow", "red"));
# .replace(old, new) is a string method that replaces all occurrences of 'old' with 'new' in the string.
# In this example, every "yellow" in 'phrase' will be changed to "red".
# It does NOT modify the original string; it returns a new string with the replacements.

