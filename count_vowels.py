# Program to count vowels in a string

def count_vowels(str):
    count = 0
    vowels= "aeiouAEIOU"
    for char in str:
        if char in vowels:
            count +=1

    return count

print(count_vowels("Python Programming"))
