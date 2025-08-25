#if  -- first condition
#else -- second condition. if none of the above conditions are true
#elif   -- more than two conditions

# Check if a number is positive, negative, or zero
number = float(input("Enter a number: "))  # Convert input to float 
if number > 0:
    print(f"{number} is a positive number.")
elif number < 0:
    print(f"{number} is a negative number.")    
else:
    print("The number is zero.")        
    