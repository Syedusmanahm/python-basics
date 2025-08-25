fruit_basket = ["apple", "banana", "cherry"]
print(fruit_basket)    # Output: ['apple', 'banana', 'cherry']


#input function simple example
name = input("Enter your name: ")  # Prompts the user to enter their name   
print("Hello, " + name + "!")  # Greets the user with their name
age = input("Enter your age: ")  # Prompts the user to enter their age
print("You are " + age + " years old.")  # Displays the user's age  
# Note: The input function always returns a string. If you need a different data type, you may need to convert it.
# For example, to get an integer input: 
age = int(input("Enter your age: "))  # Converts the input string to an integer
print("Next year, you will be " + str(age + 1) + " years old.")  # Displays the user's age next year
# Variable naming rules
# 1. Variable names must start with a letter,number or an underscore (_).   
# 2. Variable names can only contain alphanumeric characters and underscores (A-z,  
# 0-9, and _ ).
# 3. Variable names are case-sensitive (lower-case and upper case letter like age, Age and AGE are three different variables).
# 4. Variable names cannot be a reserved keyword in Python (like print, if, else, etc.).    
# 5. Variable names should be descriptive and meaningful.       
# Examples of valid variable names
