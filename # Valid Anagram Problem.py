# Valid Anagram Problem


from collections import Counter
def is_Anagram(s,t):
     return Counter(s) == Counter(t)

result = is_Anagram('farmer', 'farter')
print(result)
