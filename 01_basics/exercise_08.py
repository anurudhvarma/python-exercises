## Exercise 8: Write a program that takes a string and reverses it (e.g., “Python” becomes “nohtyP”).

## Exercise Purpose: This exercise demonstrates “Sequence Slicing.” Strings in Python are sequences, and mastering the slicing syntax is a powerful shortcut for data manipulation that would take 5-10 lines of code in other languages.

## Code:
def string_reverse(text):
    ## method 1
    # reversed_string = text[::-1]
    # return reversed_string

    ## method 2
    result = ""
    for char in text:
        result = char + result  #put each new character in front
    return result
print(string_reverse("Pynative"))