# Write a program to remove all vowels from a string

def remove_vowels(s):
    vowels= "aeiouAEIOU"
    return "".join([ch for ch in s if ch not in vowels])

print(remove_vowels("Beautiful Day"))
