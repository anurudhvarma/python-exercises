##Exercise 1: Write a Python function that accepts two integer numbers. If the product of the two numbers is less than or equal to 1000, return their product; otherwise, return their sum.

##Code: 

def input_numbers(a, b):
  if a * b <= 1000: 
    return a * b
    
  else: 
    return a + b

print(input_numbers(100, 10))
