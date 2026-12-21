## Exercise 9: Write a program to count the total number of vowels (a, e, i, o, u) present in a given sentence.

## Exercise Purpose: This exercise introduces “Membership Testing.” By checking if a character belongs to a specific group (the vowels), you learn how to filter data based on categories. This is a fundamental step toward building text-analysis tools or spam filters.

## Code:
def catching_vowels(sentence):
    count = 0 
    for i in sentence:
        if i in ['a', 'e', 'i', 'o', 'u']:
            count += 1
    return count

print(catching_vowels("hello"))