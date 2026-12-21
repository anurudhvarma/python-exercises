## Exercise 4: Write a function to remove characters from a string starting from index 0 up to n and return a new string.

## Code:
def remove_chars(text, string_slice):
    text = text[string_slice:]
    return text

print(remove_chars("pynative", 4))
print(remove_chars("pynative", 2))