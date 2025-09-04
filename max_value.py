# Program to find maximum value in a list

def find_max(num):
    max_num = num[0]
    for i in num:
        if i > max_num:
            max_num = i
    return max_num


print(find_max([1,2,3,6,9,11]))
