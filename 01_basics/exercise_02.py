##Exercise 2: Iterate through the first 10 numbers (0–9). In each iteration, print the current number, the previous number, and their sum.

## Code: 
num = 10
for i in range (0, num):

    if i == 0: 
        previous_number = 0
    
    else:
        previous_number = i - 1
        
    summ = i + previous_number

    print(f"current number is {i}, previous number is {previous_number}, sum is {summ}")


