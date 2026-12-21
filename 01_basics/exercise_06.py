## Exercise 6: Write a program that calculates the factorial of a given number (e.g., 5!) using a for loop.

## Exercise Purpose: This exercise explores “Mathematical Accumulation.” A factorial (e.g., 5! = 5*4*3*2*1) requires you to maintain a running product across multiple iterations, which is a core pattern in scientific computing.

## Code:

def factorial(n):
    result = 1
    for i in range(1, n+1):
        result *= i

    return result

print(factorial(5))