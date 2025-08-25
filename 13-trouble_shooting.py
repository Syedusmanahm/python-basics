# type error
#there is a type error in the following line
x = "5"     
y = 10
print(x + y)  # The error is caused by the line print(x + y).   The variable x is a string ("5"), while y is an integer (10). In Python, you cannot directly add a string and an integer together, which results in a TypeError.    
#How to fix:                
x = int(x)  # Convert x to an integer
print(x + y)  # Now this will work correctly and print 15       

#index error
my_list = [1, 2, 3] 
print(my_list[3])  # The error is caused by the line print(my_list[3]). Lists in Python are zero-indexed, meaning the first element is at index 0, the second at index 1, and the third at index 2. Since my_list has only three elements, trying to access index 3 results in an IndexError because it is out of range.
#How to fix:        
print(my_list[2])  # Accessing the last valid index, which is 2 

#syntex error
#name error     
print(hel) # The error is caused by the line print(hel). The variable hel is not defined anywhere in the code, leading to a NameError.  
#How to fix:
#Define the variable hel before using it, for example:      
hel = "Hello"
print(hel)  # Now this will work correctly and print "Hello"

#runtime error  
x = 10 / 0
# The error is caused by the line x = 10 / 0. Dividing any number by zero is mathematically undefined and results in a ZeroDivisionError in Python.
#How to fix:    
x = 10 / 2  # Change the divisor to a non-zero value
print(x)  # Now this will work correctly and print 5.0  

#attribute error
my_string = "Hello"     
print(my_string.push(" World"))  # The error is caused by the line print(my_string.push(" World")). The string object in Python does not have a method called push, leading to an AttributeError.
#How to fix:    
my_string = my_string + " World"  # Use string concatenation instead    
print(my_string)  # Now this will work correctly and print "Hello World"

#key error
my_dict = {"name": "Alice", "age": 25}
print(my_dict["address"])  # The error is caused by the line print(my_dict["address"]). The key "address" does not exist in the dictionary my_dict, leading to a KeyError.
#How to fix:    
print(my_dict.get("address", "Address not found"))  # Use the get method with a default value to avoid the error

#indentation error
def my_function():          
print("Hello, World!")  # The error is caused by the line print("Hello, World!"). In Python, indentation is crucial as it defines the scope of code blocks. The print statement should be indented to indicate that it is part of the function my_function.
#How to fix:    
def my_function():          
    print("Hello, World!")  # Indent the print statement to be inside the function  
my_function()  # Now this will work correctly and print "Hello, World!"

#value error
num = int("abc")  # The error is caused by the line num = int("abc"). The string "abc" cannot be converted to an integer, leading to a ValueError.
#How to fix:    
num = int("123")  # Use a valid string that represents an integer
print(num)  # Now this will work correctly and print 123
          