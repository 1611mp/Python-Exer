# Write a python program to find evens from a list

def find_evens(lst):
    evens = []
    for i in lst:
        if i % 2 == 0:
            evens.append(i)
        evens.sort()
    return evens


print(find_evens([12,13,14,2,6,9]))
