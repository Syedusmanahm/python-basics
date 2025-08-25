#logical operators are either true or false,0r 1 or 0,yes or no
#equal to ==
#not equal to !=        
#greater than >
#less than <
#greater than or equal to >=
#less than or equal to <=
#and--- Returns True if both conditions are True. Otherwise, returns False.
#or---Returns True if at least one condition is True. Returns False only if both are False.
#not---Reverses the condition. If condition is True → makes it False. If condition is False → makes it True.
x = 10
y = 5
print(x == y)  # Output: False
print(x != y)  # Output: True
print(x > y)   # Output: True
print(x < y)   # Output: False
print(x >= y)  # Output: True
print(x <= y)  # Output: False
print((x > 5) and (y < 10))  # Output: True (both are positive)
print((x > 5) and (y < 5))   # Output: False (second is not true)
print((x > 5) or (y > 10))   # Output: True
print((x < 5) or (y > 10))   # Output: False (both are false)
print(not(x > 5))  # Output: False
print(not(y > 10)) # Output: True   

"""and → both must be True

or → at least one must be True

not → reverses the result"""

#application for logical operators
age = int(input("Enter your age: "))  # Convert input to integer    
if age >= 18 and age <= 65:
    print("You are eligible to work.")  
else:
    print("You are not eligible to work.")
# Check if a number is even or odd
number = int(input("Enter a number: "))  # Convert input to integer
if number % 2 == 0:
    print(f"{number} is an even number.")
else:
    print(f"{number} is an odd number.")