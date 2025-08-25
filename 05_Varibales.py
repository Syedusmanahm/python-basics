x = 4 # numeric variable
y = "Hello" # string variable
z = 3.5 # float variable
is_active = True # boolean variable
print(x)  # Output: 4
print(y)  # Output: Hello
print(z)  # Output: 3.5
print(is_active)  # Output: True
print(type(x))  # Output: <class 'int'>
print(type(y))  # Output: <class 'str'>
print(type(z))  # Output: <class 'float'>
print(type(is_active))  # Output: <class 'bool'>
x = 10  # Reassigning x to a new value
print(x)  # Output: 10
name = "Alice"
greeting = "Hello, " + name + "!"  # String concatenation
print(greeting)  # Output: Hello, Alice!
age = 25
info = f"{name} is {age} years old."  # Formatted string
print(info)  # Output: Alice is 25 years old.
# Variable naming rules
# 1. Variable names must start with a letter,number or an underscore (_).   
# 2. Variable names can only contain alphanumeric characters and underscores (A-z, 0-9, and _ ).
# 3. Variable names are case-sensitive (lower-case and upper case letter like age, Age and AGE are three different variables).
# 4. Variable names cannot be a reserved keyword in Python (like print, if, else, etc.).    
# 5. Variable names should be descriptive and meaningful.
# Examples of valid variable names
my_variable = 10
_variable2 = "Test"
"""3y = 5.5 The error is caused by the line 3y = 5.5. In Python, variable names cannot start with a digit. This violates the variable naming rules mentioned in your comments.

How to fix:
Remove or rename 3y to a valid variable name, such as y3 or _3y.
"""

