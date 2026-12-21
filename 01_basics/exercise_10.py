## Exercise 10: Given a list of integers, find and print both the largest and the smallest numbers.

## Exercise Purpose: This exercise explores “Aggregate Functions.” While Python has built-in tools for this, understanding how to identify extremes is critical for data normalization, where you often need to find the range of a dataset before processing it.

## Code
def min_max(list):
    min_list = min(list)
    max_list = max(list)

    result = (f"largest: {max_list}, smallest: {min_list}")

    return result

print(min_max([1, 2, 3, 100, 20, 30]))