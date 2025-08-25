x = 12 # integer variable
y = 5.5 # float variable
z = "Hello" # string variable

# Convert integer to float  
a = float(x)
print(a)  # Output: 12.0
print(type(a))  # Output: <class 'float'>

# Convert float to integer
b = int(y)
print(b)  # Output: 5
print(type(b))  # Output: <class 'int'>

# Convert integer to string
c = str(x)
print(c)  # Output: "12"
print(type(c))  # Output: <class 'str'>

# Convert float to string
d = str(y)
print(d)  # Output: "5.5"       
print(type(d))  # Output: <class 'str'>

# Convert string to integer (only if the string represents a valid integer)
e = int("20")
print(e)  # Output: 20
print(type(e))  # Output: <class 'int'>

# Convert string to float (only if the string represents a valid float)
f = float("15.5")
print(f)  # Output: 15.5
print(type(f))  # Output: <class 'float'>

# Convert string to boolean
g = bool("True")  # Non-empty strings are considered True
print(g)  # Output: True
print(type(g))  # Output: <class 'bool'>
h = bool("")  # Empty string is considered False
print(h)  # Output: False
print(type(h))  # Output: <class 'bool'>    

# Convert integer to boolean
i = bool(1)  # Non-zero integers are considered True
print(i)  # Output: True
print(type(i))  # Output: <class 'bool'>
j = bool(0)  # Zero is considered False
print(j)  # Output: False
print(type(j))  # Output: <class 'bool'>

#implicit type conversion
x = 5       # integer
y = 2.0     # float
z = x + y   # x is implicitly converted to float
print(z)        # Output: 7.0
print(type(z))  # Output: <class 'float'>
# Explicit type conversion (casting)
x = 5       # integer   
y = 2.0     # float
z = int(y)  # y is explicitly converted to integer
result = x + z  # Now both are integers
print(result)        # Output: 7
print(type(result))  # Output: <class 'int'>
# Note: Explicit conversion can lead to data loss (e.g., converting float to int truncates the decimal part).
# Example of converting user input (string) to integer
age = int(input("Enter your age: "))  # Convert input string to integer
print("Next year, you will be " + str(age + 1) + " years old.")  # Display age next year
# Example of converting user input (string) to float
height = float(input("Enter your height in meters: "))  # Convert input string to float 