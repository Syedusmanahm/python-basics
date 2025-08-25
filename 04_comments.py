# This is a single-line comment
print("Hello, World!")  # This prints Hello, World!

"""
This is a multi-line comment""" 
#   It is written using triple quotes"""
''' This is a multi-line comment
 It is written using several
 single-line comments'''
print("Python is awesome!")

# You can also use comments to explain code
x = 5  # Assigning 5 to variable x
y = 10 # Assigning 10 to variable y
print(x + y)  # This will print the sum of x and y
# Comments can be used to temporarily disable code
# print("This line is commented out and won't run")
# Always remember to write meaningful comments to improve code readability


def greet():
    """This function prints a greeting message"""
    print("Hello, welcome to Python!")

print(greet.__doc__)  # Shows the docstring
greet()  # Call the function to see the greeting message