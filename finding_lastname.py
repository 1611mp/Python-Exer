# Program to find first name and lastname

def full_name(lst):
    my_list = []
    for i in lst:
        full_name = i["first"] + " " + i["last"]
        my_list.append(full_name)
    return my_list

print(full_name([{"first": "Mayank", "last": "Sharma"}]))
