## Exercise 3: Display only those characters which are present at an even index number in given string.

## Code: 
def even_char(text):
    for i in range(0, len(text), 2):
        print(text[i])
        

even_char("pynative")