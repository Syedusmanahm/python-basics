#while and for loops in python  
#while loop
i=0 #initialization
while i<5: #condition
    print(i) #body of the loop
    i+=1 #increment or decrement
#for loop
for j in range(5): #range(start,stop,step)      
    print(j)
for k in range(1,10,2): #range(start,stop,step)      
    print(k)
#nested loop
for i in range(3):
    for j in range(2):
        print(f"i={i}, j={j}")
#loop control statements
#break statement    
for i in range(5):
    if i==3:
        break
    print(i)
#continue statement
for i in range(5):
    if i==3:
        continue
    print(i)
#pass statement
for i in range(5):
    if i==3:
        pass
    print(i)
#using else with loops
for i in range(5):
    print(i)
else:
    print("Loop ended")
#using else with while loop
i=0
while i<5:
    print(i)
    i+=1
else:
    print("While loop ended")
#nested loops with else
for i in range(3):
    for j in range(2):
        print(f"i={i}, j={j}")
    else:
        print("Inner loop ended")
else:
    print("Outer loop ended")   
#application of loops
# Calculate the sum of first n natural numbers
n = int(input("Enter a number: "))  # Convert input to integer
sum = 0 # Initialize sum
for i in range(1, n + 1):
    sum += i  # Add i to sum
print(f"The sum of first {n} natural numbers is {sum}")
